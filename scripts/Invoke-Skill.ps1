<#
.SYNOPSIS
PowerShell runner for standalone skill repository mob-responsive-tablet-foldable.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mob-responsive-tablet-foldable'
)

$ErrorActionPreference = 'Stop'
$SkillId = '093'
$SkillSlug = 'mob-responsive-tablet-foldable'
$RepoUrl = 'https://github.com/vbc-official/mob-responsive-tablet-foldable.git'

$RequiredInputs = @(
    @{ Field = 'Target Form Factors'; Detail = 'Phones, iPads, Android tablets, foldables (tabletop/book postures), and ChromeOS.' },
    @{ Field = 'UI Framework'; Detail = 'Jetpack Compose (WindowSizeClass), SwiftUI (horizontalSizeClass), Flutter, or React Native.' },
    @{ Field = 'Core Screen Patterns'; Detail = 'Navigation bars/rails, list-detail feeds, modals/sheets, and media players.' },
    @{ Field = 'Orientation Policy'; Detail = 'Support for unlocked orientation and multi-window resizing.' }
)
$Checklist = @(
    'Window-size-class layout system with Compact/Medium/Expanded breakpoints.',
    'Adaptive navigation (bottom bar -> rail -> drawer) and list-detail pane implementation.',
    'State preservation across rotation, split-screen, and foldable posture changes.',
    'Verification screenshots across phone, foldable, and tablet split-screen modes.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Adaptive Layouts for Tablets, Foldables, and Multi-Window Screens'
            Category = 'Mobile, Desktop & Extensions'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
