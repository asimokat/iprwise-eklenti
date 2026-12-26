# IPRwise küresel fikri mülkiyet ve WIPO veri sunucusunu DeepSeek Harness'a ekler.
#   1) Profilin cordis.patch.yml dosyasına mcp-iprwise girdisini ekler.
#   2) 8 IPRwise skill'ini ~/.dsh/skills/iprwise-* altına kopyalar.
#   3) Çalışma kurallarını ~/.dsh/AGENTS.md içine işaretli bölüm olarak yazar.
#   4) IPRWISE_API_KEY tanımlı değilse anahtarı gizli olarak sorar; boş geçilebilir.
#      -AnahtarYenile: tanımlı olsa da yeni anahtarı sorar.
# Yeniden çalıştırmak güvenlidir: yama ikinci kez eklenmez, kurallar bölümü yenilenir.
# Bir dosya yalnız içeriği değişecekse yazılır; önce yanına .bak-<zaman> yedeği alınır.
# Kullanım: powershell -ExecutionPolicy Bypass -File deepseek-harness\kur.ps1 [-Profil desktop] [-AnahtarSorma | -AnahtarYenile]
param([string]$Profil = 'desktop', [switch]$AnahtarSorma, [switch]$AnahtarYenile)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object System.Text.UTF8Encoding $false
$burasi = Split-Path -Parent $MyInvocation.MyCommand.Path
$depo = Split-Path -Parent $burasi
$dsh = if ($env:DSH_HOME) { $env:DSH_HOME } else { Join-Path $HOME '.dsh' }
$damga = Get-Date -Format 'yyyyMMdd-HHmmss'

function Oku([string]$yol) { [IO.File]::ReadAllText($yol, $utf8) }
function Yaz([string]$yol, [string]$metin) { [IO.File]::WriteAllText($yol, $metin, $utf8) }

# 1) MCP yaması
$yama = Join-Path $dsh "profiles\$Profil\cordis.patch.yml"
if (-not (Test-Path $yama)) { throw "Bulunamadı: $yama. DeepSeek Harness'ı bir kez açıp kapatın, sonra yeniden deneyin." }
$metin = Oku $yama
$sat = if ($metin.Contains("`r`n")) { "`r`n" } else { "`n" }
$lf = $metin -replace "`r`n", "`n"
$eski = '(?m)^(?:#[^\n]*(?:iprwise|IPRWISE)[^\n]*\n)*- (?:insert:\n[ \t]+- )?id: mcp-iprwise[ \t]*\n(?:[ \t]+[^\n]*(?:\n|$))*'
$govde = ([regex]::Replace($lf, $eski, '')).TrimEnd("`n")
$parca = (Oku (Join-Path $burasi 'cordis.patch.yml')) -replace "`r`n", "`n"
$yeni = $(if ($govde.Length) { $govde + "`n" } else { '' }) + $parca
if (-not $yeni.EndsWith("`n")) { $yeni += "`n" }
if ($yeni -ceq $lf) {
  Write-Host 'IPRwise MCP yaması zaten güncel; dokunulmadı.'
} else {
  Copy-Item $yama "$yama.bak-$damga"
  Yaz $yama ($yeni -replace "`n", $sat)
  Write-Host "IPRwise MCP yaması yazıldı. Yedek: $yama.bak-$damga"
}

# 2) Skill'ler (diğer eklentilerle çakışmaması için iprwise-* ön ekiyle kopyalanır)
$skillKok = Join-Path $dsh 'skills'
New-Item -ItemType Directory -Force -Path $skillKok | Out-Null
$skillEsleme = @{
  'filing-strategy'    = 'iprwise-filing-strategy'
  'pre-filing-check'   = 'iprwise-pre-filing-check'
  'foreign-associate'  = 'iprwise-foreign-associate'
  'refusal-triage'     = 'iprwise-refusal-triage'
  'ip-watch-and-leads' = 'iprwise-watch-and-leads'
  'invoice-audit'      = 'iprwise-invoice-audit'
  'patent-dossier'     = 'iprwise-patent-dossier'
  'get-started'        = 'iprwise-get-started'
}
foreach ($k in $skillEsleme.Keys) {
  $kaynakSkill = Join-Path $depo "skills\$k"
  if (-not (Test-Path $kaynakSkill)) { throw "Eksik klasör: $kaynakSkill. Depoyu yeniden indirin." }
  $hedef = Join-Path $skillKok $skillEsleme[$k]
  if (Test-Path $hedef) { Remove-Item $hedef -Recurse -Force }
  Copy-Item $kaynakSkill $hedef -Recurse
}
Write-Host "$($skillEsleme.Count) IPRwise skill'i kopyalandı: $skillKok"

# 3) Çalışma kuralları (işaretler arasındaki bölüm her çalıştırmada yenilenir)
$agents = Join-Path $dsh 'AGENTS.md'
$bas = '<!-- iprwise:baslangic -->'
$son = '<!-- iprwise:bitis -->'
$bolum = "$bas`n" + ((Oku (Join-Path $burasi 'AGENTS.md')) -replace "`r`n", "`n").TrimEnd() + "`n$son`n"
$eskiHam = if (Test-Path $agents) { Oku $agents } else { $null }
$eskiMetin = "$eskiHam" -replace "`r`n", "`n"
$i = $eskiMetin.IndexOf($bas, [StringComparison]::Ordinal)
$j = $eskiMetin.IndexOf($son, [StringComparison]::Ordinal)
if ($i -ge 0 -and $j -gt $i) {
  $yeniMetin = $eskiMetin.Substring(0, $i) + $bolum + $eskiMetin.Substring($j + $son.Length).TrimStart("`n")
} elseif ($eskiMetin.Trim()) {
  $yeniMetin = $eskiMetin.TrimEnd() + "`n`n" + $bolum
} else {
  $yeniMetin = $bolum
}
if ($yeniMetin -ceq $eskiMetin) {
  Write-Host 'IPRwise çalışma kuralları zaten güncel; dokunulmadı.'
} else {
  if ($null -ne $eskiHam) { Copy-Item $agents "$agents.bak-$damga" }
  Yaz $agents $(if ("$eskiHam".Contains("`r`n")) { $yeniMetin -replace "`n", "`r`n" } else { $yeniMetin })
  Write-Host "IPRwise çalışma kuralları yazıldı: $agents"
}

# 4) Anahtar
if ([Environment]::GetEnvironmentVariable('IPRWISE_API_KEY', 'User') -and -not $AnahtarYenile) {
  Write-Host 'IPRWISE_API_KEY tanımlı. Anahtarı değiştirdiyseniz betiği -AnahtarYenile ile çalıştırın.'
} elseif ($AnahtarSorma) {
  Write-Host 'IPRWISE_API_KEY henüz tanımlı değil. https://www.iprwise.com/ai adresinden kişisel anahtarınızı (iprw_key_...) alıp tanımlayın.'
} else {
  $gizli = Read-Host 'IPRwise kişisel anahtarınızı yapıştırın (iprw_key_ ile başlar; boş geçebilirsiniz)' -AsSecureString
  $bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($gizli)
  $a = [Runtime.InteropServices.Marshal]::PtrToStringAuto($bstr)
  [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr)
  if ($a) {
    [Environment]::SetEnvironmentVariable('IPRWISE_API_KEY', $a.Trim(), 'User')
    Write-Host 'IPRWISE_API_KEY kaydedildi.'
  } else {
    Write-Host 'Anahtar girilmedi; daha sonra https://www.iprwise.com/ai üzerinden alıp tanımlayabilirsiniz.'
  }
}
Write-Host "Tamamlandı. DeepSeek Harness'ı sistem tepsisinden tamamen kapatıp yeniden açın; aletler mcp__iprwise__ adıyla görünür."
