<#
.SYNOPSIS
PowerShell runner for standalone skill repository str-lean-validation-problem-interviews.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/str-lean-validation-problem-interviews'
)

$ErrorActionPreference = 'Stop'
$SkillId = '376'
$SkillSlug = 'str-lean-validation-problem-interviews'
$RepoUrl = 'https://github.com/vbc-official/str-lean-validation-problem-interviews.git'

$RequiredInputs = @(
    @{ Field = 'Target Persona & Segment'; Detail = 'Specific job title, company size, or consumer profile experiencing the workflow pain.' },
    @{ Field = 'Riskiest Assumption'; Detail = 'The single unproven hypothesis that would invalidate the business if false.' },
    @{ Field = 'Interview & Experiment Budget'; Detail = 'Target sample size (e.g., 15-20 interviews), ad spend cap, and timeline.' },
    @{ Field = 'Pass/Fail Threshold'; Detail = 'Pre-committed quantitative conversion rate or commitment metric required to proceed.' }
)
$Checklist = @(
    'Assumption Risk Matrix with ranked test priorities',
    'Non-leading customer discovery interview script and synthesis log',
    'Smoke-test landing page or concierge experiment report with conversion metrics',
    'Go / Narrow / Pivot decision memo backed by verbatim buyer evidence'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lean Startup Problem Validation and Smoke-Test Experiments'
            Category = 'Startup, SaaS & Business Finance'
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
