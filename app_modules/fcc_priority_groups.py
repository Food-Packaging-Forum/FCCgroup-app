"""FCC priority groups page: browse the FCC universe by priority group."""

import re
from html import escape
from typing import Dict, List, Optional

import pandas as pd
import streamlit as st

from fccgroup.constants import (
    EXPOSURE_GROUPS_CONCERN,
    EXTERNAL_GROUPS_CONCERN,
    IMPORTANT_GROUPS,
    PRIORITY_GROUPS_CONCERN,
)

from app_modules.config import (
    CAS_COLUMN_INPUT,
    CAS_MAIN_UNIVERSE_COLUMN,
    EXTERNAL_SOURCES_ICON,
    FCC_UNIVERSE_PATH,
    FOOD_CONTACT_CHEMICAL_COLUMN,
    HAZARD_COLUMN,
    HIGH_EXPOSURE_ICON,
    HIGH_HAZARD_ICON,
    IMPORTANT_GROUP_UNIVERSE_COLUMN,
    IMPORTANT_GROUPS_COLUMN,
    IN_FCCDB_COLUMN,
    IN_FCCMIGEX_COLUMN,
    NOT_AN_FCC_LABEL,
    PRIORITY_GROUP_UNIVERSE_COLUMN,
    PRIORITY_GROUPS_COLUMN,
    SMILES_COLUMN_INPUT,
    TIER_OF_FCCPRIO_COLUMN,
)
from app_modules.results_section import RESULTS_TABLE_KEY, render_results_section
from app_modules.styles import apply_group_button_styles

SELECTED_GROUP_KEY = "priority_group_selected"
GROUP_SEARCH_KEY = "priority_group_search"
GROUP_REASONS_KEY = "priority_group_reasons"
# In-page link targets for jumping between the groups and the data.
# Streamlit replaces the id of a heading with one derived from its text, so the
# groups target is an element of its own and the data target is the id Streamlit
# gives the results section's "Summary Dashboard" heading.
GROUPS_ANCHOR_ID = "fcc-groups"
RESULTS_ANCHOR_ID = "summary-dashboard"
# Keyed widgets in the results section; their state must not outlive the selected group.
RESULTS_WIDGET_KEYS = ("groups_multiselect", "logic_operator", "download_scope_selector", RESULTS_TABLE_KEY)

# Important groups that are not priority groups, in fccgroup's order.
OTHER_IMPORTANT_GROUPS = [g for g in dict.fromkeys(IMPORTANT_GROUPS) if g not in PRIORITY_GROUPS_CONCERN]
ALL_GROUPS = [*PRIORITY_GROUPS_CONCERN, *OTHER_IMPORTANT_GROUPS]

# Group filter chips: reason for inclusion -> groups included for it.
REASON_FILTERS = {
    "🅗 Hazard": frozenset(PRIORITY_GROUPS_CONCERN),
    "🅔 Exposure": frozenset(EXPOSURE_GROUPS_CONCERN),
    "🅧 External": frozenset(EXTERNAL_GROUPS_CONCERN),
}
# Blocks per line on wide screens; more than two lines means the scroll area overflows.
BLOCKS_PER_LINE = 4

# Longest first so a name that contains another one (or a comma) wins the match.
_GROUP_PATTERN = re.compile(
    "|".join(re.escape(group) for group in sorted(ALL_GROUPS, key=len, reverse=True))
)


def _group_icons(group: str) -> str:
    """Colored icons telling why a group is included; several can apply."""
    return " ".join(
        icon
        for icon, members in (
            (HIGH_HAZARD_ICON, PRIORITY_GROUPS_CONCERN),
            (HIGH_EXPOSURE_ICON, EXPOSURE_GROUPS_CONCERN),
            (EXTERNAL_SOURCES_ICON, EXTERNAL_GROUPS_CONCERN),
        )
        if group in members
    )


def _visible_groups(groups: List[str], query: str, reasons: List[str], selected: Optional[str]) -> List[str]:
    """Groups whose name contains the search text and that have any of the chosen reasons.

    The selected group always stays, so the active choice never disappears from view.
    """
    query = query.strip().lower()
    reason_members = [REASON_FILTERS[reason] for reason in reasons]
    return [
        group for group in groups
        if group == selected or (
            query in group.lower()
            and (not reason_members or any(group in members for members in reason_members))
        )
    ]


def _fcc_status(in_fccdb: bool, in_fccmigex: bool) -> str:
    """FCC status label in the wording the results table expects."""
    if in_fccdb and in_fccmigex:
        return "In FCCdb and FCCmigex"
    if in_fccdb:
        return "In FCCdb"
    if in_fccmigex:
        return "In FCCmigex"
    return NOT_AN_FCC_LABEL


def _split_groups(value: object) -> frozenset:
    """Groups listed in a comma-separated cell.

    Some group names contain commas themselves, so the cell is matched against
    the known names instead of being split on commas.
    """
    return frozenset(_GROUP_PATTERN.findall(value)) if isinstance(value, str) else frozenset()


@st.cache_data(show_spinner="Loading FCC universe...")
def load_group_universe() -> pd.DataFrame:
    """One row per chemical of the FCC universe, shaped like analysis results.

    Rows sharing a `casId main` describe the same chemical, so only one is kept and
    its main CAS is shown as the CAS. Chemicals without any group are kept.
    """
    universe_df = pd.read_excel(FCC_UNIVERSE_PATH, dtype={CAS_COLUMN_INPUT: str, CAS_MAIN_UNIVERSE_COLUMN: str})
    universe_df = universe_df.drop_duplicates(subset=CAS_MAIN_UNIVERSE_COLUMN).reset_index(drop=True)

    in_fccdb = pd.to_numeric(universe_df[IN_FCCDB_COLUMN], errors="coerce").fillna(0) > 0
    in_fccmigex = pd.to_numeric(universe_df[IN_FCCMIGEX_COLUMN], errors="coerce").fillna(0) > 0

    results_df = pd.DataFrame({
        CAS_COLUMN_INPUT: universe_df[CAS_MAIN_UNIVERSE_COLUMN],
        SMILES_COLUMN_INPUT: universe_df[SMILES_COLUMN_INPUT].fillna(""),
        FOOD_CONTACT_CHEMICAL_COLUMN: [_fcc_status(db, migex) for db, migex in zip(in_fccdb, in_fccmigex)],
        TIER_OF_FCCPRIO_COLUMN: universe_df[TIER_OF_FCCPRIO_COLUMN].fillna(""),
        HAZARD_COLUMN: universe_df[HAZARD_COLUMN].fillna(""),
        IMPORTANT_GROUPS_COLUMN: universe_df[IMPORTANT_GROUP_UNIVERSE_COLUMN].fillna(""),
        PRIORITY_GROUPS_COLUMN: universe_df[PRIORITY_GROUP_UNIVERSE_COLUMN].fillna(""),
    })
    results_df["_groups"] = [
        _split_groups(important) | _split_groups(priority)
        for important, priority in zip(results_df[IMPORTANT_GROUPS_COLUMN], results_df[PRIORITY_GROUPS_COLUMN])
    ]
    return results_df


def _group_counts(universe_df: pd.DataFrame) -> Dict[str, int]:
    """Chemicals per group."""
    counts = {group: 0 for group in ALL_GROUPS}
    for groups in universe_df["_groups"]:
        for group in groups:
            counts[group] += 1
    return counts


def _reset_results_widgets() -> None:
    for key in RESULTS_WIDGET_KEYS:
        st.session_state.pop(key, None)


def _select_group(group: str) -> None:
    """Button callback: select a group, or deselect it when it is already active."""
    _reset_results_widgets()
    st.session_state[SELECTED_GROUP_KEY] = None if st.session_state.get(SELECTED_GROUP_KEY) == group else group


def _clear_selection() -> None:
    _reset_results_widgets()
    st.session_state[SELECTED_GROUP_KEY] = None


def render_priority_groups_page() -> None:
    """Render the group buttons and, for the selected group, the standard results section."""
    apply_group_button_styles()

    universe_df = load_group_universe()
    counts = _group_counts(universe_df)
    selected = st.session_state.get(SELECTED_GROUP_KEY)

    # Without a selection the table lists every chemical of the universe.
    group_df = universe_df
    if selected is not None:
        group_df = universe_df[universe_df["_groups"].map(lambda row_groups: selected in row_groups)]

    st.markdown(
        f"""
        <div id="{GROUPS_ANCHOR_ID}" class="jump-anchor"></div>
        <h2 class="workflow-section-title">
            <span class="highlight">Select an FCC Group</span>
        </h2>
        """,
        unsafe_allow_html=True,
    )
    # Right under the title, so users who do not want a group can skip every block at once.
    target = f"{len(group_df):,} chemicals" if selected is None else f"{escape(selected)}, {len(group_df):,}"
    st.markdown(
        f'<a class="group-jump-link" href="#{RESULTS_ANCHOR_ID}">↓ Go to the data ({target})</a>',
        unsafe_allow_html=True,
    )
    st.markdown(
        "<p>Click on group for which you would like to explore all known food contact chemicals (FCCs). Icons signify the reason for"
        f" inclusion: {HIGH_HAZARD_ICON} “high-hazard” , {HIGH_EXPOSURE_ICON} “high-exposure”,"
        f" and/or {EXTERNAL_SOURCES_ICON} “identified by external sources”.</p>",
        unsafe_allow_html=True,
    )
    st.info(
        "More information on how important and priority groups are defined, and on the criteria for including"
        " chemicals in these groups, is provided in the supplementary information of the publication"
        " ([DOI: 10.5281/zenodo.20747119](https://doi.org/10.5281/zenodo.20747119)).",
        icon="ℹ️",
    )

    search_col, reason_col = st.columns([3, 2], vertical_alignment="center")
    with search_col:
        query = st.text_input(
            "Search groups",
            key=GROUP_SEARCH_KEY,
            placeholder="🔍 Search groups, e.g. phthalate",
            label_visibility="collapsed",
        )
    with reason_col:
        reasons = st.pills(
            "Reason for inclusion",
            options=list(REASON_FILTERS),
            selection_mode="multi",
            key=GROUP_REASONS_KEY,
            label_visibility="collapsed",
            help="Show only the groups included for any of the chosen reasons:"
            " high-hazard, high-exposure, or identified by external sources.",
        )
    is_filtered = bool(query.strip() or reasons)

    shown = 0
    for index, (heading, groups) in enumerate(
        (("Priority groups", PRIORITY_GROUPS_CONCERN), ("Other important groups", OTHER_IMPORTANT_GROUPS))
    ):
        visible = _visible_groups(groups, query, reasons, selected)
        if not visible:
            continue
        shown += len(visible)
        count_text = f" ({len(visible)} of {len(groups)})" if is_filtered else ""
        st.markdown(
            f'<p class="group-buttons-title">{heading}{count_text}</p>'
            f'<p class="group-swipe-hint">Swipe sideways to see all {len(visible)} groups →</p>',
            unsafe_allow_html=True,
        )
        # Each section in its own box: on wide screens CSS caps its height and lets it
        # scroll on its own, so both sections and the data stay close together.
        with st.container(key=f"group_scroll_{index}"):
            # One flex row per section: CSS wraps it into a grid on wide screens and
            # turns it into a single sideways-scrolling strip on phones.
            with st.container(key=f"group_grid_{index}", horizontal=True):
                for group in visible:
                    with st.container(key=f"group_card_{group}"):
                        st.button(
                            f"{group} ({counts[group]})",
                            key=f"priority_group_button_{group}",
                            type="primary" if group == selected else "secondary",
                            use_container_width=True,
                            on_click=_select_group,
                            args=(group,),
                        )
                        st.markdown(f'<div class="group-icons">{_group_icons(group)}</div>', unsafe_allow_html=True)
        if len(visible) > 2 * BLOCKS_PER_LINE:
            # Shown on wide screens only, where the box scrolls on its own.
            st.markdown(
                f'<p class="group-scroll-hint">Scroll inside the box to see all {len(visible)} groups ↓</p>',
                unsafe_allow_html=True,
            )
    if not shown:
        st.caption("No group matches your search and filters.")

    st.markdown(
        f'<div class="back-to-groups"><a class="group-jump-link" href="#{GROUPS_ANCHOR_ID}">↑ Back to the groups</a></div>',
        unsafe_allow_html=True,
    )
    render_results_section(
        group_df.drop(columns="_groups").reset_index(drop=True),
        on_clear=_clear_selection,
        title="Explore Results",
    )
