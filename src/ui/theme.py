import streamlit as st


def apply_theme():
    """Apply the shared visual theme across all Expensa pages."""

    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Urbanist:wght@500;600;700&family=Inter:wght@400;500;600;700&family=Cairo:wght@400;600&display=swap');

        :root {
            --ink: #35313F; --muted: #56525F; --line: #ECEBEF;
            --canvas: #F4F4F4; --surface: #FFFFFF; --soft: #F3F3F5;
            --lavender: #C8B8F7; --lavender-soft: #DED1FC; --violet: #5237B8;
            --edge: #C9BBF7; --lime-deep: #A9D065; --ease: .2s ease;
            --lime: #E0F0CB;
            --body: 'Inter', 'Cairo', sans-serif;
            --display: 'Urbanist', 'Cairo', sans-serif;
        }

        /* Base */
        :root, .stApp { color-scheme: light; }
        .stApp { background: var(--canvas); color: var(--ink); font-family: var(--body); }
        .stApp p, .stApp label, .stApp input, .stApp textarea, .stApp button { font-family: var(--body); }
        h1, h2, h3, [data-testid="stHeading"] * { font-family: var(--display) !important; color: var(--ink) !important; font-weight: 600 !important; }
        .block-container { max-width: 1180px; padding-top: 0 !important; padding-bottom: 3rem !important; }
        #MainMenu, footer, [data-testid="stDecoration"], [data-testid="stAppDeployButton"] { display: none !important; }
        header[data-testid="stHeader"] { background: transparent !important; pointer-events: none; }
        header[data-testid="stHeader"] button { pointer-events: auto; }
        [data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"] button, [data-testid="stSidebarCollapseButton"] button {
            background: #FFF !important; border: 1px solid var(--edge) !important; color: var(--ink) !important; visibility: visible !important; }
        [data-testid="stExpandSidebarButton"] *, [data-testid="stSidebarCollapsedControl"] *, [data-testid="stSidebarCollapseButton"] * { color: var(--ink) !important; }

        /* Sidebar: floating white panel */
        section[data-testid="stSidebar"] { background: var(--canvas) !important; border: 0 !important; }
        section[data-testid="stSidebar"] > div:first-child { background: var(--surface); margin: 12px 0 12px 12px; height: calc(100% - 24px); border-radius: 22px; }
        [data-testid="stSidebarNav"] { display: none !important; }
        .exp-sidebar-brand { display: flex; align-items: center; gap: 10px; padding: 0 4px 22px; }
        .exp-sidebar-icon { position: relative; width: 34px; height: 30px; font-size: 0; }
        .exp-sidebar-icon::before, .exp-sidebar-icon::after { content: ""; position: absolute; border-radius: 50%; width: 22px; height: 22px; }
        .exp-sidebar-icon::before { left: 0; bottom: 0; background: var(--lavender); }
        .exp-sidebar-icon::after { right: 0; top: 0; background: var(--lime); mix-blend-mode: multiply; }
        .stApp .exp-sidebar-name { font-family: var(--display); font-size: 22px; font-weight: 700; margin: 0; line-height: 1.1; }
        .stApp .exp-sidebar-caption { font-size: 9px; color: var(--muted); margin: 0; letter-spacing: .8px; }
        .stApp .exp-sidebar-section { font-size: 10px; font-weight: 600; color: var(--muted); letter-spacing: 1px; margin: 0 10px 6px; }
        [data-testid="stSidebar"] [data-testid="stPageLink"] a { min-height: 44px; padding: 10px 14px; border-radius: 13px; }
        [data-testid="stSidebar"] [data-testid="stPageLink"] a * { color: var(--ink) !important; font-weight: 500; }
        [data-testid="stSidebar"] [data-testid="stPageLink"] a:hover { background: var(--soft); }
        [data-testid="stSidebar"] [data-testid="stPageLink"] a[aria-current="page"] { background: var(--lavender-soft); }
        .exp-sidebar-info { margin-top: 32px; padding: 16px; border-radius: 16px; background: var(--lime); }
        .stApp .exp-sidebar-info-title { font-size: 13px; font-weight: 600; margin: 0 0 6px; }
        .stApp .exp-sidebar-info-text { font-size: 11.5px; line-height: 1.6; margin: 0; }

        /* Top bar: stays in view while the page scrolls */
        [data-testid="stElementContainer"]:has(.exp-topbar), .element-container:has(.exp-topbar) {
            position: sticky; top: 0; z-index: 999; background: var(--canvas); }
        .exp-topbar { display: flex; align-items: center; gap: 10px; padding: 12px 4px 12px 52px; border-bottom: 1px solid var(--edge); background: var(--canvas);
            box-shadow: 0 0 0 100vmax var(--canvas); clip-path: inset(-24px -100vmax 0 -100vmax); }
        .exp-topbar-icon { position: relative; width: 34px; height: 30px; font-size: 0; }
        .exp-topbar-icon::before, .exp-topbar-icon::after { content: ""; position: absolute; border-radius: 50%; width: 22px; height: 22px; }
        .exp-topbar-icon::before { left: 0; bottom: 0; background: var(--lavender); }
        .exp-topbar-icon::after { right: 0; top: 0; background: var(--lime); mix-blend-mode: multiply; }
        .stApp .exp-topbar-name { font-family: var(--display); font-size: 20px; font-weight: 700; margin: 0; line-height: 1.2; }
        .stApp .exp-topbar-caption { font-size: 12px; color: var(--muted); margin: 0; }

        /* Hero: lavender profile-style card */
        .exp-hero { background: var(--lavender); border-radius: 24px; padding: 28px 30px; margin-bottom: 18px; }
        .exp-eyebrow { display: inline-block; background: #FFF; color: var(--ink); border-radius: 30px; padding: 5px 12px; font-size: 10px; font-weight: 600; }
        .stApp h1.exp-hero-title { font-size: clamp(34px, 4.5vw, 50px) !important; font-weight: 500 !important; line-height: 1.25 !important; margin: 8px 0 4px !important; padding: 0; }
        .exp-gradient-text { display: inline-block; background: #FFF; color: var(--violet); border-radius: 40px; padding: 0 18px; }
        .stApp .exp-hero-description { max-width: 640px; font-size: 13.5px; line-height: 1.7; margin: 0; color: #35303F; }

        /* Cards */
        [data-testid="stForm"], [data-testid="stVerticalBlockBorderWrapper"], .st-key-history_table {
            background: var(--surface); border: 1px solid var(--line) !important; border-radius: 20px !important; }
        [data-testid="stForm"] { padding: 24px !important; }
        [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stForm"] { border: 0 !important; padding: 0 !important; }
        .stApp .exp-card-heading { font-family: var(--display); font-size: 21px; font-weight: 600; margin: 0; }
        .stApp .exp-card-subheading { color: var(--muted); font-size: 12px; margin: 0 0 14px; }

        /* Metrics */
        [data-testid="stMetric"] { background: var(--surface); border: 1px solid var(--line); border-radius: 20px; padding: 18px 20px; }
        [data-testid="stMetricValue"] { font-family: var(--display); font-weight: 600; font-size: 32px; color: var(--ink); }
        [data-testid="stMetricLabel"] * { color: #55505F !important; font-size: 12px; }
        .st-key-summary [data-testid="stColumn"]:nth-child(1) [data-testid="stMetric"] { background: var(--lime); }
        .st-key-summary [data-testid="stColumn"]:nth-child(2) [data-testid="stMetric"] { background: var(--lavender-soft); }

        /* Text contrast */
        [data-testid="stMarkdownContainer"], [data-testid="stWidgetLabel"] *, [data-testid="stCheckbox"] p { color: var(--ink); }
        [data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * { color: var(--muted) !important; opacity: 1 !important; }
        [data-testid="stTooltipIcon"] svg { color: var(--violet); stroke: var(--violet); }

        /* Inputs: every wrapper layer is light, so no dark layer can show through */
        
        .stApp input, .stApp textarea, [data-testid="stNumberInput"] button {
            background: #FFF !important; color: var(--ink) !important; -webkit-text-fill-color: var(--ink); caret-color: var(--ink); }
        .stApp input, .stApp textarea { font-size: 14px; unicode-bidi: plaintext; }
        .stApp input::placeholder, .stApp textarea::placeholder { color: #76717F !important; -webkit-text-fill-color: #76717F; opacity: 1; }
        
        
        
        [data-testid="stFileUploaderDropzone"] { background: #FFF !important; border: 1px dashed var(--violet); border-radius: 16px; }
        [data-testid="stFileUploader"] *, [data-testid="stFileUploaderDropzone"] * { color: var(--ink) !important; }

        /* Popups: date picker, menus, tooltips, toasts */
        [data-testid="stToast"] {
            background-color: #FFF; color: var(--ink) !important; }
        
        

        /* Checkboxes and toggles */
        
        [data-testid="stCheckbox"] label:has(input:checked) > span { background-color: var(--violet); }
        
        [data-testid="stCheckbox"] label:has(input:checked) > div:first-of-type:not([data-testid]) { background-color: var(--violet); }

        /* Buttons: white secondary, lavender primary, green confirm */
        .stApp .stButton > button, .stApp [data-testid="stFormSubmitButton"] button, [data-testid="stFileUploader"] button, [data-testid="stPageLink-NavLink"] {
            border-radius: 40px; min-height: 42px; font-weight: 600; background: #FFF !important; color: var(--ink) !important; border: 1px solid var(--edge) !important;
            transition: transform var(--ease), box-shadow var(--ease), background-color var(--ease); }
        .stApp button p, .stApp button span { color: inherit !important; }
        .stApp [data-testid="stFormSubmitButton"] button { background: var(--lavender) !important; }
        .stApp [data-testid="stForm"]:has([data-testid="stCheckbox"]) [data-testid="stFormSubmitButton"] button { background: var(--lime) !important; border-color: var(--lime-deep) !important; }
        .stApp .stButton > button:hover, .stApp [data-testid="stFormSubmitButton"] button:hover { box-shadow: 0 6px 16px rgba(82,55,184,.18); }
        .stApp button:focus-visible, .stApp a:focus-visible { outline: 2px solid var(--violet) !important; outline-offset: 2px; }

        /* Alerts and expander */
        [data-testid="stAlert"] > div, [data-testid="stExpander"] details { border-radius: 16px; }
        [data-testid="stAlert"] * { color: var(--ink) !important; }
        [data-testid="stExpander"] details { background: #FFF; }
        [data-testid="stExpander"] summary, [data-testid="stExpander"] summary * { color: var(--ink) !important; background: #FFF; }
        [data-testid="stCode"] pre, [data-testid="stCode"] code { background: var(--soft) !important; color: var(--ink) !important; }
        [data-testid="stCode"] code * { color: var(--ink) !important; }

        /* History table */
        .st-key-history_table { padding: 16px; }
        .st-key-history_head { background: var(--lavender-soft); border-radius: 12px; padding: 10px 12px; }
        .st-key-history_table [class*="st-key-row_"] { border-bottom: 1px solid var(--line); padding: 6px 12px; }
        .exp-th { font-size: 10px; font-weight: 700; text- color: var(--muted); }
        .exp-td { font-size: 13px; overflow-wrap: anywhere; unicode-bidi: plaintext; }
        .exp-strong { font-weight: 600; }
        .exp-chip { display: inline-block; background: var(--lavender-soft); color: var(--violet); border-radius: 20px; padding: 3px 10px; font-size: 11px; font-weight: 600; }
        .exp-label { display: none; }

        @media (max-width: 800px) {
            .st-key-history_head { display: none; }
            .st-key-history_table [data-testid="stHorizontalBlock"] { flex-direction: column; gap: 4px; }
            .st-key-history_table [data-testid="stColumn"] { width: 100% !important; flex: 1 1 100% !important; }
            .exp-label { display: inline-block; width: 110px; color: var(--muted); font-size: 11px; font-weight: 400; }
            .exp-hero { padding: 22px 20px; }
        }

        /* Footer */
        .exp-footer { margin-top: 28px; display: flex; justify-content: center; align-items: center; gap: 8px; color: var(--muted); font-size: 12px; }
        .exp-footer-dot { width: 8px; height: 8px; border-radius: 50%; background: var(--lime-deep); }
        .exp-credit { text-align: center; font-size: 11px; color: var(--muted); margin-top: 4px; }

        /* Motion */
        
        [data-testid="stMetric"], .exp-sidebar-info, [data-testid="stSidebar"] [data-testid="stPageLink"] a, .st-key-history_table [class*="st-key-row_"] {
            transition: transform var(--ease), box-shadow var(--ease), background-color var(--ease); }
        .st-key-history_table [class*="st-key-row_"]:hover { background: #F8F7FB; }
        @media (prefers-reduced-motion: reduce) {
            .stApp * { transition: none !important; }
        }
        /* Sidebar navigation: hover is soft green, current page is lavender */
        section[data-testid="stSidebar"] > div:first-child { background: #FDFCFF; border: 1px solid var(--line); }
        .stApp [data-testid="stSidebar"] [data-testid="stPageLink"] a { background: transparent !important; border: 1px solid transparent !important; }
        .stApp [data-testid="stSidebar"] [data-testid="stPageLink"] a:hover { background: var(--lime) !important; }
        .stApp:not(:has(.exp-page-history)) .st-key-nav_submit [data-testid="stPageLink"] a,
        .stApp:has(.exp-page-history) .st-key-nav_history [data-testid="stPageLink"] a {
            background: var(--lavender) !important; border-color: #AD9AEF !important; }
        .stApp:not(:has(.exp-page-history)) .st-key-nav_submit a *, .stApp:has(.exp-page-history) .st-key-nav_history a * { font-weight: 700 !important; }
        [data-testid="stSidebar"] [data-testid="stIconMaterial"] { color: var(--violet) !important; }

        /* Fixed header: cancel Streamlit's negative margin so the background covers the full bar */
        [data-testid="stElementContainer"]:has(.exp-topbar) [data-testid="stMarkdownContainer"] { margin-bottom: 0; }

        /* Sidebar resize handle */
        [data-testid="stSidebarResizeHandle"], section[data-testid="stSidebar"] div[style*="col-resize"] { display: none !important; }
        [data-testid="stExpandSidebarButton"] *, [data-testid="stSidebarCollapsedControl"] *, [data-testid="stSidebarCollapseButton"] * { color: var(--violet) !important; }

        /* Table row spacing */
        .st-key-history_table { gap: .35rem; }
        .st-key-history_table [data-testid="stMarkdownContainer"] { margin-bottom: 0; }
        .st-key-history_table [class*="st-key-row_"] { min-height: 60px; justify-content: center; padding: 12px; }
        .exp-td { line-height: 1.5; }

        /* Toggle: lavender track and handle when off, violet track with green handle when on */
        
        
        .stApp [data-testid="stCheckbox"] label:has(input:checked) > div:first-of-type:not([data-testid]) { background-color: #7C62E0 !important; }
        .stApp [data-testid="stCheckbox"] label:has(input:checked) > div:first-of-type:not([data-testid]) > div { background-color: var(--lime) !important; }
        .stApp [data-testid="stCheckbox"] label:has(input:checked) > span { background-color: #7C62E0 !important; border-color: #7C62E0 !important; }

        /* Alerts, dividers, spinner */
        [data-testid="stAlert"] > div:has([data-testid="stAlertContentInfo"]) { background: var(--lavender-soft) !important; }
        [data-testid="stAlert"] > div:has([data-testid="stAlertContentSuccess"]) { background: var(--lime) !important; }
        .stApp hr { border-color: var(--line) !important; }
        [data-testid="stSpinner"] i { border-color: var(--lavender) !important; border-top-color: var(--violet) !important; }
        /* Sidebar toggle: one color, open or closed */
        [data-testid="stSidebarCollapseButton"] button, [data-testid="stSidebarCollapsedControl"] button,
        [data-testid="stExpandSidebarButton"], header[data-testid="stHeader"] button[data-testid="stBaseButton-headerNoPadding"],
        [data-testid="stSidebarCollapseButton"] button *, [data-testid="stSidebarCollapsedControl"] button *,
        [data-testid="stExpandSidebarButton"] *, header[data-testid="stHeader"] button[data-testid="stBaseButton-headerNoPadding"] * {
            color: var(--violet) !important; -webkit-text-fill-color: var(--violet) !important; opacity: 1 !important; }
        [data-testid="stSidebarCollapseButton"] svg, [data-testid="stSidebarCollapsedControl"] svg,
        [data-testid="stExpandSidebarButton"] svg { fill: var(--violet) !important; }

        /* Help icon */
        .stApp [data-testid="stTooltipIcon"] svg, .stApp [data-testid="stTooltipHoverTarget"] svg {
            color: var(--violet) !important; stroke: var(--violet) !important; fill: none !important; opacity: 1 !important; }

        /* Tooltip: clear the dark wrappers, then draw one light box */
        
        body div[data-testid="stTooltipContent"][data-testid] {
            background: #F1EDFE !important; border: 1px solid var(--edge) !important; border-radius: 12px !important;
            box-shadow: 0 8px 22px rgba(82,55,184,.16) !important; padding: 10px 14px !important;
            max-width: min(280px, 90vw); height: auto; overflow: visible; overflow-wrap: anywhere; }
        body div[data-testid="stTooltipContent"] * { color: var(--ink) !important; font-size: 13px; line-height: 1.5; }
        /* Help icon: just the circled question mark, no frame around it */
        .stApp [data-testid="stTooltipIcon"], .stApp [data-testid="stTooltipIcon"] div,
        .stApp [data-testid="stTooltipIcon"] button, .stApp [data-testid="stWidgetLabel"] [data-testid="stTooltipHoverTarget"] button {
            background: transparent !important; border: 0 !important; box-shadow: none !important;
            outline: none !important; padding: 0 !important; min-height: 0 !important; }
        .stApp [data-testid="stTooltipIcon"] button:focus-visible svg { border-radius: 50%; outline: 2px solid var(--violet); outline-offset: 1px; }
        /* Upload area: before and after choosing a file */
        .stApp [data-testid="stFileUploader"] div, .stApp [data-testid="stFileUploader"] section,
        .stApp [data-testid="stFileUploader"] ul, .stApp [data-testid="stFileUploader"] li { background-color: transparent !important; border-color: var(--edge); }
        .stApp [data-testid="stFileUploaderDropzone"] { background-color: #F8F6FE !important; border: 1px dashed #9C87EA !important; border-radius: 16px; padding: 18px; transition: background-color var(--ease), border-color var(--ease); }
        .stApp [data-testid="stFileUploaderDropzone"]:hover { background-color: #F2F8E4 !important; border-color: var(--lime-deep) !important; }
        .stApp [data-testid="stFileUploaderDropzone"]:focus-within { border-color: var(--violet) !important; box-shadow: 0 0 0 3px var(--lavender-soft); }
        .stApp [data-testid="stFileUploaderFile"], .stApp [data-testid="stFileChip"] { background-color: #F8F6FE !important; border: 1px solid var(--edge) !important; border-radius: 14px; padding: 8px 10px; }
        .stApp [data-testid="stFileUploader"] small, .stApp [data-testid="stFileUploader"] small * { color: var(--muted) !important; opacity: 1; }
        .stApp [data-testid="stFileUploader"] svg { color: var(--violet) !important; }

        /* Date input */
        
        .stApp [data-testid="stDateInput"] svg { color: var(--violet) !important; fill: var(--violet) !important; }

        /* Calendar popup */
        
        
        
        
        
        
        
        
        
        
        
        
        
        /* Expense filters and export */
        .st-key-filters { background: #FFF; border: 1px solid var(--line); border-radius: 20px; padding: 20px; }
        .stApp [data-testid="stDownloadButton"] button { border-radius: 40px; min-height: 42px; font-weight: 600; background: var(--lime) !important; color: var(--ink) !important; border: 1px solid var(--lime-deep) !important; }
        .stApp [data-testid="stDownloadButton"] button:hover:enabled { background: #CFE7A3 !important; }
        .stApp [data-testid="stDownloadButton"] button:disabled { background: var(--soft) !important; border-color: var(--line) !important; color: #8B8696 !important; }
        /* Filter card */
        .st-key-filters { gap: .75rem; box-shadow: 0 8px 24px rgba(82,55,184,.06); }
        .st-key-filters [data-testid="stMarkdownContainer"] { margin-bottom: 0; }
        .exp-match { font-size: 13px; color: var(--muted); }
        .stApp .st-key-filters .stButton > button { background: var(--lavender-soft) !important; }
        .stApp .st-key-filters .stButton > button:hover { background: var(--lavender) !important; }

        /* Empty states and notices share the card shape */
        [data-testid="stAlert"] { border: 1px solid var(--line); border-radius: 16px; overflow: hidden; }
        /* Text fields, dropdowns and date fields */
        body [data-testid="stTextInputRootElement"], body [data-testid="stTextAreaRootElement"], body [data-testid="stSelectbox"] [role="group"], body [data-testid="stDateInputField"] { background: #FFFFFF !important; border: 1px solid var(--lavender) !important; border-radius: 14px !important; transition: border-color .15s ease, box-shadow .15s ease; }
        body [data-testid="stTextInputRootElement"] *, body [data-testid="stTextAreaRootElement"] *, body [data-testid="stSelectbox"] [role="group"] *, body [data-testid="stDateInputField"] * { background-color: transparent !important; color: var(--ink) !important; -webkit-text-fill-color: var(--ink); caret-color: var(--ink); }
        body [data-testid="stTextInputRootElement"]:hover, body [data-testid="stTextAreaRootElement"]:hover, body [data-testid="stSelectbox"] [role="group"]:hover, body [data-testid="stDateInputField"]:hover { border-color: #9F87EC !important; }
        body [data-testid="stTextInputRootElement"]:focus-within, body [data-testid="stTextAreaRootElement"]:focus-within, body [data-testid="stSelectbox"] [role="group"]:focus-within, body [data-testid="stDateInputField"]:focus-within { border-color: #8B72E0 !important; box-shadow: 0 0 0 3px rgba(200,184,247,.45) !important; }
        body input::placeholder, body textarea::placeholder, body [data-testid="stDateInputField"] [data-placeholder] { color: #77737F !important; -webkit-text-fill-color: #77737F !important; opacity: 1; }
        body [data-testid="stTextInputRootElement"] svg, body [data-testid="stTextAreaRootElement"] svg, body [data-testid="stSelectbox"] [role="group"] svg, body [data-testid="stDateInputField"] svg { color: var(--violet) !important; }

        /* Dropdown menus and calendar popups */
        body [data-testid="stSelectboxVirtualDropdown"], body [data-testid="stDateInputCalendar"], body [data-testid="stDateInputHeaderPickerPopover"] { background: #FFFFFF !important; border: 1px solid var(--lavender) !important; border-radius: 16px !important; box-shadow: 0 10px 28px rgba(53,49,63,.10) !important; }
        body [data-testid="stSelectboxVirtualDropdown"] *, body [data-testid="stDateInputCalendar"] *, body [data-testid="stDateInputHeaderPickerPopover"] * { background-color: transparent !important; color: var(--ink) !important; -webkit-text-fill-color: var(--ink); border-color: var(--line) !important; }
        body [data-testid="stSelectboxVirtualDropdown"] svg, body [data-testid="stDateInputCalendar"] svg, body [data-testid="stDateInputHeaderPickerPopover"] svg { color: var(--violet) !important; }
        body [data-testid="stSelectboxVirtualDropdown"] [data-hovered], body [data-testid="stDateInputCalendar"] [data-hovered], body [data-testid="stDateInputHeaderPickerPopover"] [data-hovered], body [data-testid="stSelectboxVirtualDropdown"] [role="option"][data-focused], body [data-testid="stDateInputCalendar"] [role="option"][data-focused], body [data-testid="stDateInputHeaderPickerPopover"] [role="option"][data-focused] { background-color: var(--lime) !important; border-radius: 10px; }
        body [data-testid="stSelectboxVirtualDropdown"] [data-selected], body [data-testid="stDateInputCalendar"] [data-selected], body [data-testid="stDateInputHeaderPickerPopover"] [data-selected], body [data-testid="stSelectboxVirtualDropdown"] [role="option"][aria-selected="true"], body [data-testid="stDateInputCalendar"] [role="option"][aria-selected="true"], body [data-testid="stDateInputHeaderPickerPopover"] [role="option"][aria-selected="true"] { background-color: var(--lavender) !important; border-radius: 10px; font-weight: 600; }
        body [data-testid="stDateInputCalendar"] [data-today] { box-shadow: inset 0 0 0 2px #8DB34F; border-radius: 10px; }
        body [data-testid="stDateInputCalendar"] [data-outside-month], body [data-testid="stDateInputCalendar"] [data-disabled] { color: #9C98A5 !important; -webkit-text-fill-color: #9C98A5; }

        @media (prefers-reduced-motion: reduce) { .stApp * { transition: none !important; } }
        /* Notices stay light: neutral by default, then tinted by type */
        .stApp [data-testid="stAlertContainer"] { background: #F3F3F5 !important; }
        .stApp [data-testid="stAlertContainer"]:has([data-testid="stAlertContentInfo"]) { background: var(--lavender-soft) !important; }
        .stApp [data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) { background: var(--lime) !important; }
        /* Remove the default accent left on checkboxes, calendar hover and input hints */
        .stApp [data-testid="stCheckbox"] label div { border-color: #8B72E0 !important; }
        body [data-testid="stDateInputCalendar"] [data-hovered]:not([data-today]) { box-shadow: inset 0 0 0 1px #8DB34F !important; }
        body [data-testid="stDateInputCalendar"] [data-today]::after { background: #8DB34F !important; }
        body [data-testid="stDateInputCalendar"] [data-today] { color: var(--ink) !important; text-decoration-color: #8DB34F !important; }
        body [data-testid="InputInstructions"], body [data-testid="InputInstructions"] * { color: var(--muted) !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar():
    """Render consistent Expensa sidebar branding and navigation."""

    with st.sidebar:
        st.markdown(
            """
            <div class="exp-sidebar-brand">
                <div class="exp-sidebar-icon">🧾</div>
                <div>
                    <p class="exp-sidebar-name">Expensa</p>
                    <p class="exp-sidebar-caption">EXPENSE MANAGEMENT</p>
                </div>
            </div>
            <p class="exp-sidebar-section">WORKSPACE</p>
            """,
            unsafe_allow_html=True,
        )

        with st.container(key="nav_submit"):
            st.page_link(
                "app.py",
                label="Submit Expense",
                icon=":material/add_circle:",
            )
        with st.container(key="nav_history"):
            st.page_link(
                "pages/expense_history.py",
                label="Expense History",
                icon=":material/receipt_long:",
            )

        st.markdown(
            """
            <div class="exp-sidebar-info">
                <p class="exp-sidebar-info-title">Your workspace</p>
                <p class="exp-sidebar-info-text">
                    Submit receipts, review AI extractions, and view confirmed expenses.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_topbar():
    """Render the sticky brand header across pages."""

    st.markdown(
        """
        <div class="exp-topbar">
            <div class="exp-topbar-icon">🧾</div>
            <div>
                <p class="exp-topbar-name">Expensa</p>
                <p class="exp-topbar-caption">Smart Expense Management</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_footer():
    """Render the shared footer note."""

    st.markdown(
        """
        <div class="exp-footer">
            <span class="exp-footer-dot"></span>
            Expensa | Smart Expense Management
        </div>
        <div class="exp-credit">Designed &amp; Developed by Yasmine</div>
        """,
        unsafe_allow_html=True,
    )