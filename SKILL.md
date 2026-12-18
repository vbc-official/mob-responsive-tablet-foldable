---
name: mob-responsive-tablet-foldable
description: >-
  Use when: Adapting a phone-only app for iPad, Android tablets, and foldable devices (Galaxy Z Fold, Pixel Fold). Builds adaptive mobile layouts that scale cleanly across phones, tablets, foldables, split-screen multi-window modes, and desktop-class window resizing. Produces: Window-size-class layout system with Compact/Medium/Expanded breakpoints. | Kích hoạt khi cần: Bố cục Thích ứng cho Máy tính bảng, Màn hình gập và Đa cửa sổ - Xây dựng giao diện mobile thích ứng mượt mà trên điện thoại, máy tính bảng, thiết bị màn hình gập, chế độ chia đôi đa cửa sổ và thay đổi kích thước kiểu desktop..
---

# Adaptive Layouts for Tablets, Foldables, and Multi-Window Screens (Bố cục Thích ứng cho Máy tính bảng, Màn hình gập và Đa cửa sổ)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Mobile, Desktop & Extensions | **Repository:** `vbc-official/mob-responsive-tablet-foldable`
> **VI Summary:** Xây dựng giao diện mobile thích ứng mượt mà trên điện thoại, máy tính bảng, thiết bị màn hình gập, chế độ chia đôi đa cửa sổ và thay đổi kích thước kiểu desktop.

## 1. When to Use / Khi nào kích hoạt
- Adapting a phone-only app for iPad, Android tablets, and foldable devices (Galaxy Z Fold, Pixel Fold).
- Supporting Android Large Screen app quality guidelines and iPadOS Stage Manager / Split View.
- Implementing canonical master-detail (list-detail) and navigation-rail patterns.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Design against live window size classes (Compact, Medium, Expanded) rather than hardcoded device-type checks.
- Preserve user state and scroll position seamlessly across configuration changes, rotation, and fold/unfold transitions.
- Constrain readable line lengths and card widths on wide screens using responsive grids instead of stretching phone UIs.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Form Factors** | Phones, iPads, Android tablets, foldables (tabletop/book postures), and ChromeOS. |
| **UI Framework** | Jetpack Compose (WindowSizeClass), SwiftUI (horizontalSizeClass), Flutter, or React Native. |
| **Core Screen Patterns** | Navigation bars/rails, list-detail feeds, modals/sheets, and media players. |
| **Orientation Policy** | Support for unlocked orientation and multi-window resizing. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Window width breakpoints: Compact < 600dp, Medium 600-839dp, Expanded >= 840dp.
- Keep optimal prose/form column width between 480dp and 720dp on large screens; center or split into two panes.
- Never query UIScreen.main.bounds or physical display metrics for layout; always use the current window/container bounds.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Checking UIDevice.current.userInterfaceIdiom == .pad and breaking iPad Split View where the app is Compact width.
- [!] Locking portrait orientation on Android, causing letterboxing on tablets and Play Store large-screen warnings.
- [!] Losing scroll position or resetting form inputs when a foldable opens or closes.

### Verification Checklist
- [ ] Window-size-class layout system with Compact/Medium/Expanded breakpoints.
- [ ] Adaptive navigation (bottom bar -> rail -> drawer) and list-detail pane implementation.
- [ ] State preservation across rotation, split-screen, and foldable posture changes.
- [ ] Verification screenshots across phone, foldable, and tablet split-screen modes.
