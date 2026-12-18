# Adaptive Layouts for Tablets, Foldables, and Multi-Window Screens (Bố cục Thích ứng cho Máy tính bảng, Màn hình gập và Đa cửa sổ)

> **Category / Danh mục:** Mobile, Desktop & Extensions | **Repository:** `vbc-official/mob-responsive-tablet-foldable` | **License:** MIT

- **EN:** Builds adaptive mobile layouts that scale cleanly across phones, tablets, foldables, split-screen multi-window modes, and desktop-class window resizing.
- **VI:** **Bố cục Thích ứng cho Máy tính bảng, Màn hình gập và Đa cửa sổ** - Xây dựng giao diện mobile thích ứng mượt mà trên điện thoại, máy tính bảng, thiết bị màn hình gập, chế độ chia đôi đa cửa sổ và thay đổi kích thước kiểu desktop.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Adaptive Layouts for Tablets, Foldables, and Multi-Window Screens** (**Bố cục Thích ứng cho Máy tính bảng, Màn hình gập và Đa cửa sổ**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Adapting a phone-only app for iPad, Android tablets, and foldable devices (Galaxy Z Fold, Pixel Fold).
- Supporting Android Large Screen app quality guidelines and iPadOS Stage Manager / Split View.
- Implementing canonical master-detail (list-detail) and navigation-rail patterns.

**Sample Prompts (EN / VI):**
- *"Use `mob-responsive-tablet-foldable` to execute Adaptive Layouts for Tablets, Foldables, and Multi-Window Screens for my current project."*
- *"Áp dụng skill `mob-responsive-tablet-foldable` (Bố cục Thích ứng cho Máy tính bảng, Màn hình gập và Đa cửa sổ) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Adaptive Layouts for Tablets, Foldables, and Multi-Window Screens."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Design against live window size classes (Compact, Medium, Expanded) rather than hardcoded device-type checks.
- Preserve user state and scroll position seamlessly across configuration changes, rotation, and fold/unfold transitions.
- Constrain readable line lengths and card widths on wide screens using responsive grids instead of stretching phone UIs.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Form Factors** | Phones, iPads, Android tablets, foldables (tabletop/book postures), and ChromeOS. |
| **UI Framework** | Jetpack Compose (WindowSizeClass), SwiftUI (horizontalSizeClass), Flutter, or React Native. |
| **Core Screen Patterns** | Navigation bars/rails, list-detail feeds, modals/sheets, and media players. |
| **Orientation Policy** | Support for unlocked orientation and multi-window resizing. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Form Factors": "<Phones, iPads, Android tablets, foldables (table>",
  "UI Framework": "<Jetpack Compose (WindowSizeClass), SwiftUI (hori>",
  "Core Screen Patterns": "<Navigation bars/rails, list-detail feeds, modals>",
  "Orientation Policy": "<Support for unlocked orientation and multi-windo>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Adopt Window Size Classes and Breakpoints
  - Compute width/height window size classes dynamically on resize (Compact < 600dp, Medium 600-839dp, Expanded >= 840dp).
  - Remove hardcoded screenOrientation="portrait" locks that break tablet and foldable UX.

### Step 2: Implement Adaptive Navigation Chrome
  - Switch from bottom navigation bar (Compact) to Navigation Rail (Medium) or permanent Drawer (Expanded).
  - Respect safe-area insets, cutouts, and system bars across all orientations.

### Step 3: Build Canonical List-Detail and Multi-Column Grids
  - Show single-pane navigation on Compact widths and two-pane list-detail on Medium/Expanded widths.
  - Use adaptive grid columns (e.g., GridCells.Adaptive(minSize = 280.dp)) with max-width content containers.

### Step 4: Handle Foldable Hinges and State Continuity
  - Use Jetpack WindowManager FoldingFeature or equivalent hinge bounds to avoid placing controls under a fold.
  - Persist active selection and form state in ViewModel / SavedStateHandle / SceneStorage across fold transitions.

### Step 5: Test Across Resizable Emulators and Split-Screen
  - Test 1/3, 1/2, and 2/3 split-screen sizes on iPadOS and Android Resizable Emulator.
  - Verify touch targets, keyboard shortcuts, and hover states for external keyboards/trackpads.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Window width breakpoints: Compact < 600dp, Medium 600-839dp, Expanded >= 840dp.
- Keep optimal prose/form column width between 480dp and 720dp on large screens; center or split into two panes.
- Never query UIScreen.main.bounds or physical display metrics for layout; always use the current window/container bounds.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Checking UIDevice.current.userInterfaceIdiom == .pad and breaking iPad Split View where the app is Compact width.
- [!] Locking portrait orientation on Android, causing letterboxing on tablets and Play Store large-screen warnings.
- [!] Losing scroll position or resetting form inputs when a foldable opens or closes.

### Verification Checklist
- [ ] Window-size-class layout system with Compact/Medium/Expanded breakpoints.
- [ ] Adaptive navigation (bottom bar -> rail -> drawer) and list-detail pane implementation.
- [ ] State preservation across rotation, split-screen, and foldable posture changes.
- [ ] Verification screenshots across phone, foldable, and tablet split-screen modes.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/mob-responsive-tablet-foldable.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\mob-responsive-tablet-foldable` (Windows) or `~/.gemini/config/plugins/mob-responsive-tablet-foldable` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/mob-responsive-tablet-foldable/` into `.agents/skills/mob-responsive-tablet-foldable` or `.claude/skills/mob-responsive-tablet-foldable`.

### Repository Layout / Cấu trúc tệp
```text
mob-responsive-tablet-foldable/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/mob-responsive-tablet-foldable/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
