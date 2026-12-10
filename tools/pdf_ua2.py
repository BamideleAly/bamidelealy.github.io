#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Bamidele Aly
# SPDX-License-Identifier: MIT
"""Post-Chromium ISO 14289-2:2024 (PDF/UA-2) structure and artifact remediation."""

from __future__ import annotations

import pikepdf
from pikepdf import Array, Dictionary, Name, Operator, String

PDF2_NS_URI = "http://iso.org/pdf2/ssn"
TAG_REMAP = {
    "/Art": "/Sect",
    "/Section": "/Sect",
    "/Center": "/Div",
    "/Header": "/Aside",
    "/Footer": "/Aside",
    "/BlockQuote": "/Div",
}
INLINE_TAGS = {
    "/Span",
    "/Strong",
    "/Em",
    "/Link",
    "/Code",
    "/Sub",
    "/Sup",
    "/Quote",
    "/Reference",
}
GROUPING_NO_INLINE = {"/Document", "/Sect", "/Aside", "/Div", "/Part", "/Art"}
TABLE_STRUCT_ONLY = {
    Name("/Table"),
    Name("/TR"),
    Name("/THead"),
    Name("/TBody"),
    Name("/TFoot"),
}
STATE_BOUNDARY_OPS = {"q", "Q", "BT", "ET"}
DRAW_OPS = {
    "m",
    "l",
    "c",
    "v",
    "y",
    "h",
    "re",
    "S",
    "s",
    "f",
    "F",
    "f*",
    "B",
    "B*",
    "b",
    "b*",
    "n",
    "Tj",
    "TJ",
    "'",
    '"',
    "Do",
    "sh",
    "BI",
}


def _close_artifact(out: list[tuple[list[object], Operator]], art_depth: int) -> int:
    if art_depth == 1:
        out.append(([], Operator("EMC")))
        return 0
    return art_depth


def _is_real_or_artifact_mc(operands: list[object]) -> bool:
    if operands and operands[0] == Name("/Artifact"):
        return True
    return (
        len(operands) > 1
        and isinstance(operands[1], Dictionary)
        and "/MCID" in operands[1]
    )


def _enter_mc(
    out: list[tuple[list[object], Operator]],
    operands: list[object],
    op: Operator,
    mc_depth: int,
    art_depth: int,
) -> tuple[int, int]:
    if mc_depth == 0 and (art_depth > 0 or not _is_real_or_artifact_mc(operands)):
        if art_depth == 0:
            out.append(([Name("/Artifact")], Operator("BMC")))
            art_depth = 1
        out.append((operands, op))
        return 0, art_depth + 1
    art_depth = _close_artifact(out, art_depth)
    out.append((operands, op))
    return mc_depth + 1, art_depth


def _step_operator(
    out: list[tuple[list[object], Operator]],
    operands: list[object],
    op: Operator,
    mc_depth: int,
    art_depth: int,
) -> tuple[int, int]:
    op_name = str(op)
    if op_name in ("BMC", "BDC"):
        return _enter_mc(out, operands, op, mc_depth, art_depth)
    if op_name == "EMC":
        if art_depth > 1:
            out.append((operands, op))
            return 0, art_depth - 1
        art_depth = _close_artifact(out, art_depth)
        out.append((operands, op))
        return max(0, mc_depth - 1), art_depth
    if mc_depth == 0 and op_name in STATE_BOUNDARY_OPS:
        art_depth = _close_artifact(out, art_depth)
    elif mc_depth == 0 and op_name in DRAW_OPS and art_depth == 0:
        out.append(([Name("/Artifact")], Operator("BMC")))
        art_depth = 1
    out.append((operands, op))
    return mc_depth, art_depth


def _rewrite_stream_artifacts(owner: pikepdf.Object) -> bytes:
    out: list[tuple[list[object], Operator]] = []
    mc_depth = 0
    art_depth = 0
    for operands, op in pikepdf.parse_content_stream(owner):
        mc_depth, art_depth = _step_operator(
            out, list(operands), op, mc_depth, art_depth
        )
    _close_artifact(out, art_depth)
    return pikepdf.unparse_content_stream(out)


def _process_xobjects(owner: pikepdf.Object, seen: set[tuple[int, int]]) -> None:
    resources = owner.get("/Resources")
    if not isinstance(resources, Dictionary) or "/XObject" not in resources:
        return
    xobjs = resources["/XObject"]
    if not isinstance(xobjs, Dictionary):
        return
    for key in list(xobjs.keys()):
        xobj = xobjs[key]
        objgen = xobj.objgen
        if (objgen != (0, 0) and objgen in seen) or xobj.get("/Subtype") != Name(
            "/Form"
        ):
            continue
        seen.add(objgen)
        xobj.write(_rewrite_stream_artifacts(xobj))
        _process_xobjects(xobj, seen)


def wrap_untagged_as_artifacts(pdf: pikepdf.Pdf) -> None:
    """Wrap untagged page and Form XObject drawing runs in /Artifact BMC ... EMC."""
    seen: set[tuple[int, int]] = set()
    for page in pdf.pages:
        page.obj.Contents = pdf.make_stream(_rewrite_stream_artifacts(page.obj))
        _process_xobjects(page.obj, seen)


def _is_content_ref(item: object) -> bool:
    if isinstance(item, int):
        return True
    return isinstance(item, Dictionary) and item.get("/Type") in (
        Name("/MCR"),
        Name("/OBJR"),
    )


def _is_struct_elem(item: object) -> bool:
    return isinstance(item, Dictionary) and not _is_content_ref(item)


def _make_elem(
    pdf: pikepdf.Pdf, tag: str, ns2: Dictionary, parent: Dictionary, kids: list[object]
) -> Dictionary:
    node = pdf.make_indirect(
        Dictionary(
            {
                "/Type": Name("/StructElem"),
                "/S": Name(tag),
                "/NS": ns2,
                "/P": parent,
                "/K": Array(kids),
            }
        )
    )
    if "/Pg" in parent:
        node["/Pg"] = parent["/Pg"]
    for child in kids:
        if _is_struct_elem(child):
            child["/P"] = node
    return node


def _wrap_grouping_inlines(
    pdf: pikepdf.Pdf, elem: Dictionary, ns2: Dictionary, k_list: list[object]
) -> list[object]:
    new_k: list[object] = []
    run: list[object] = []
    for item in k_list:
        raw_s = str(item.get("/S", "")) if _is_struct_elem(item) else ""
        mapped_s = TAG_REMAP.get(raw_s, raw_s)
        if _is_content_ref(item) or mapped_s in INLINE_TAGS:
            run.append(item)
        else:
            if run:
                new_k.append(_make_elem(pdf, "/P", ns2, elem, list(run)))
                run.clear()
            new_k.append(item)
    if run:
        new_k.append(_make_elem(pdf, "/P", ns2, elem, list(run)))
    elem["/K"] = Array(new_k)
    return new_k


def _is_lbl(item: object) -> bool:
    return _is_struct_elem(item) and str(item.get("/S")) == "/Lbl"


def _is_lbl_or_lbody(item: object) -> bool:
    return _is_struct_elem(item) and str(item.get("/S")) in ("/Lbl", "/LBody")


def _normalize_list_item(
    pdf: pikepdf.Pdf, elem: Dictionary, ns2: Dictionary, k_list: list[object]
) -> list[object]:
    if not k_list or all(_is_lbl_or_lbody(c) for c in k_list):
        return k_list
    lbls = [c for c in k_list if _is_lbl(c)]
    rest = [c for c in k_list if not _is_lbl(c)]
    out = list(lbls)
    if rest:
        out.append(_make_elem(pdf, "/LBody", ns2, elem, rest))
    elem["/K"] = Array(out)
    return out


def _ensure_doc_root(
    pdf: pikepdf.Pdf, st_root: Dictionary, ns2: Dictionary
) -> Dictionary:
    raw_k = st_root.get("/K")
    kids = (
        list(raw_k)
        if isinstance(raw_k, Array)
        else ([raw_k] if raw_k is not None else [])
    )
    if (
        len(kids) == 1
        and _is_struct_elem(kids[0])
        and kids[0].get("/S") == Name("/Document")
    ):
        doc_elem = kids[0]
    else:
        doc_elem = _make_elem(pdf, "/Document", ns2, st_root, kids)
        st_root["/K"] = Array([doc_elem])
    doc_elem["/NS"] = ns2
    return doc_elem


def _normalize_elem_tag(elem: Dictionary, ns2: Dictionary, title: str) -> str:
    raw = str(elem.get("/S", "/Span"))
    s_name = TAG_REMAP.get(raw, raw)
    elem["/S"] = Name(s_name)
    elem["/NS"] = ns2
    if s_name == "/Figure" and "/Alt" not in elem and "/ActualText" not in elem:
        elem["/Alt"] = String(f"Figure: {title}")
    return s_name


def _rewrite_kids(
    pdf: pikepdf.Pdf, elem: Dictionary, ns2: Dictionary, s_name: str, eff_group: bool
) -> list[object]:
    k_val = elem.get("/K")
    if k_val is None:
        return []
    k_list = list(k_val) if isinstance(k_val, Array) else [k_val]
    if eff_group:
        return _wrap_grouping_inlines(pdf, elem, ns2, k_list)
    if s_name == "/LI":
        return _normalize_list_item(pdf, elem, ns2, k_list)
    return k_list


def _walk_struct(
    pdf: pikepdf.Pdf,
    elem: Dictionary,
    ns2: Dictionary,
    title: str,
    in_grouping: bool,
    visited: set[tuple[int, int]],
) -> None:
    objgen = elem.objgen
    if objgen != (0, 0) and objgen in visited:
        return
    if objgen != (0, 0):
        visited.add(objgen)
    s_name = _normalize_elem_tag(elem, ns2, title)
    eff_group = (s_name in GROUPING_NO_INLINE) or (
        s_name == "/NonStruct" and in_grouping
    )
    for child in _rewrite_kids(pdf, elem, ns2, s_name, eff_group):
        if _is_struct_elem(child):
            _walk_struct(pdf, child, ns2, title, eff_group, visited)


def _record_direct_mcid(
    owner: Dictionary,
    item: object,
    artifact_mcids: dict[tuple[int, int], set[int]],
) -> bool:
    if isinstance(item, int) and "/Pg" in owner:
        artifact_mcids.setdefault(owner["/Pg"].objgen, set()).add(int(item))
        return True
    if (
        isinstance(item, Dictionary)
        and item.get("/Type") == Name("/MCR")
        and "/Pg" in item
    ):
        artifact_mcids.setdefault(item["/Pg"].objgen, set()).add(int(item["/MCID"]))
        return True
    return False


def _rewrite_mcids_to_artifacts(page_obj: pikepdf.Object, bad_mcids: set[int]) -> bytes:
    out: list[tuple[list[object], Operator]] = []
    for operands, op in pikepdf.parse_content_stream(page_obj):
        props = operands[1] if str(op) == "BDC" and len(operands) == 2 else None
        if isinstance(props, Dictionary) and props.get("/MCID") in bad_mcids:
            out.append(([Name("/Artifact")], Operator("BMC")))
        else:
            out.append((list(operands), op))
    return pikepdf.unparse_content_stream(out)


def _strip_table_mcids(
    obj: Dictionary, artifact_mcids: dict[tuple[int, int], set[int]]
) -> None:
    k_val = obj.get("/K")
    if k_val is None:
        return
    k_list = list(k_val) if isinstance(k_val, Array) else [k_val]
    kept = [
        item for item in k_list if not _record_direct_mcid(obj, item, artifact_mcids)
    ]
    if len(kept) != len(k_list):
        obj["/K"] = Array(kept)


def _demote_table_grid_mcids(pdf: pikepdf.Pdf) -> None:
    """Convert Chromium collapsed table-border MCIDs on Table/TR into /Artifact."""
    artifact_mcids: dict[tuple[int, int], set[int]] = {}
    for obj in pdf.objects:
        if isinstance(obj, Dictionary) and obj.get("/S") in TABLE_STRUCT_ONLY:
            _strip_table_mcids(obj, artifact_mcids)
    for page in pdf.pages:
        bad = artifact_mcids.get(page.obj.objgen)
        if bad:
            page.obj.Contents = pdf.make_stream(
                _rewrite_mcids_to_artifacts(page.obj, bad)
            )


def remediate_pdf_ua2(pdf: pikepdf.Pdf, title: str) -> None:
    """Remediate an open pikepdf.Pdf to ISO 14289-2:2024 (PDF/UA-2) compliance."""
    wrap_untagged_as_artifacts(pdf)
    _demote_table_grid_mcids(pdf)
    root = pdf.Root
    if "/StructTreeRoot" not in root:
        return
    vp = root.get("/ViewerPreferences", Dictionary())
    vp["/DisplayDocTitle"] = True
    root["/ViewerPreferences"] = vp
    st_root = root["/StructTreeRoot"]
    if "/RoleMap" in st_root:
        del st_root["/RoleMap"]
    ns2 = pdf.make_indirect(
        Dictionary({"/Type": Name("/Namespace"), "/NS": String(PDF2_NS_URI)})
    )
    st_root["/Namespaces"] = Array([ns2])
    doc_elem = _ensure_doc_root(pdf, st_root, ns2)
    _walk_struct(pdf, doc_elem, ns2, title, True, set())
