# IMPRESORA CON IA, de @ia.enlocal. Gratis. Necesita Windows y Ollama (https://ollama.com).
# Todo se hace en tu ordenador. Lo unico que sale a internet es el nombre de tu ciudad, para pedir el tiempo a open-meteo.com.
# Uso:  impresora.ps1            -> menu
#       impresora.ps1 periodico  -> imprime el periodico sin preguntar nada
#       anade  -Pdf              -> guarda un PDF en vez de gastar papel
param([string]$Haz = "menu", [switch]$Pdf, [string]$Texto = "", [string]$Modelo = "qwen3.5:2b")
# Con una buena tarjeta grafica, cambia arriba qwen3.5:2b por qwen3.5:9b: escribe mejor.
$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [Text.Encoding]::UTF8
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Add-Type -AssemblyName System.Drawing
$Carpeta = Join-Path ([Environment]::GetFolderPath("MyDocuments")) "Impresora IA"
New-Item -ItemType Directory -Force $Carpeta | Out-Null
$Agenda = Join-Path $Carpeta "agenda.txt"; $Lista = Join-Path $Carpeta "lista.txt"; $Ciudad = Join-Path $Carpeta "ciudad.txt"; $Portada = Join-Path $Carpeta "portada.png"
if (-not (Test-Path $Agenda)) { "31/12 21:00 Cena de Nochevieja (borra esta linea y escribe las tuyas, una por fila: dia/mes hora que toca)" | Set-Content $Agenda -Encoding UTF8 }
if (-not (Test-Path $Lista)) { New-Item -ItemType File $Lista | Out-Null }
$Es = [Globalization.CultureInfo]::GetCultureInfo("es-ES")

function Ask-IA([string]$Orden, [double]$Imaginacion = 0.4, $Formato = $null) {
  $c = @{ model = $Modelo; stream = $false; think = $false; options = @{ temperature = $Imaginacion; seed = (Get-Random -Maximum 99999) }; messages = @(@{ role = "user"; content = $Orden }) }
  if ($Formato) { $c.format = $Formato }
  $b = [Text.Encoding]::UTF8.GetBytes(($c | ConvertTo-Json -Depth 9))
  try { $r = Invoke-WebRequest "http://127.0.0.1:11434/api/chat" -Method Post -Body $b -ContentType "application/json" -UseBasicParsing -TimeoutSec 600 }
  catch { throw "La IA no contesta. Abre Ollama y comprueba que has descargado el modelo con:  ollama pull $Modelo" }
  $t = ([Text.Encoding]::UTF8.GetString($r.RawContentStream.ToArray()) | ConvertFrom-Json).message.content
  return ($t -replace '[*#`]', '').Trim()
}

function Send-Hoja([string]$Titulo, [string]$Cuerpo, [int]$Letra = 14, [string]$Dibujo = "") {
  $doc = New-Object Drawing.Printing.PrintDocument
  $doc.DocumentName = $Titulo
  if ($Pdf) {
    $f = Join-Path $Carpeta ((($Titulo -replace '[^\p{L}\p{N} ]', '').Trim() -replace '^(.{0,60}).*$', '$1') + ".pdf")
    $doc.PrinterSettings.PrinterName = "Microsoft Print to PDF"; $doc.PrinterSettings.PrintToFile = $true; $doc.PrinterSettings.PrintFileName = $f
  }
  $doc.PrintController = New-Object Drawing.Printing.StandardPrintController
  $doc.DefaultPageSettings.Margins = New-Object Drawing.Printing.Margins 70, 70, 70, 70
  $est = @{ Queda = $Cuerpo; Primera = $true }
  $doc.add_PrintPage({ param($s, $e)
    $g = $e.Graphics; $m = $e.MarginBounds; $y = [single]$m.Top
    if ($est.Primera) {
      $ft = New-Object Drawing.Font "Georgia", 26, ([Drawing.FontStyle]::Bold)
      $h = $g.MeasureString($Titulo, $ft, [int]$m.Width).Height
      $g.DrawString($Titulo, $ft, [Drawing.Brushes]::Black, (New-Object Drawing.RectangleF $m.Left, $y, $m.Width, $h)); $y += $h + 6
      $g.DrawLine((New-Object Drawing.Pen ([Drawing.Color]::Black), 2), $m.Left, $y, $m.Right, $y); $y += 18
      if ($Dibujo -and (Test-Path $Dibujo)) {
        $im = [Drawing.Image]::FromFile($Dibujo); $k = [Math]::Min($m.Width / $im.Width, 520 / $im.Height)
        $g.DrawImage($im, [single]($m.Left + ($m.Width - $im.Width * $k) / 2), $y, [single]($im.Width * $k), [single]($im.Height * $k)); $y += $im.Height * $k + 20; $im.Dispose()
      }
      $est.Primera = $false
    }
    $fc = New-Object Drawing.Font "Georgia", $Letra
    $caja = New-Object Drawing.RectangleF $m.Left, $y, $m.Width, ($m.Bottom - $y)
    $n = 0; $lin = 0
    $sf = New-Object Drawing.StringFormat; $sf.FormatFlags = [Drawing.StringFormatFlags]::LineLimit   # nunca media linea al final
    $null = $g.MeasureString($est.Queda, $fc, $caja.Size, $sf, [ref]$n, [ref]$lin)
    $g.DrawString($est.Queda, $fc, [Drawing.Brushes]::Black, $caja, $sf)
    $est.Queda = $est.Queda.Substring([Math]::Min($n, $est.Queda.Length)); $e.HasMorePages = ($n -gt 0 -and $est.Queda.Trim().Length -gt 0)
  }.GetNewClosure())
  $doc.Print()
  if ($Pdf) { Write-Host "PDF guardado: $f" -ForegroundColor Green } else { Write-Host "Enviado a: $($doc.PrinterSettings.PrinterName)" -ForegroundColor Green }
}

function Get-Tiempo {
  if (-not (Test-Path $Ciudad)) { return "" }
  try {
    $n = [Uri]::EscapeDataString((Get-Content $Ciudad -Encoding UTF8 -TotalCount 1).Trim())
    $l = (Invoke-RestMethod "https://geocoding-api.open-meteo.com/v1/search?name=$n&count=1&language=es" -TimeoutSec 20).results[0]
    $la = $l.latitude.ToString([Globalization.CultureInfo]::InvariantCulture); $lo = $l.longitude.ToString([Globalization.CultureInfo]::InvariantCulture)
    $d = (Invoke-RestMethod "https://api.open-meteo.com/v1/forecast?latitude=$la&longitude=$lo&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&timezone=auto&forecast_days=1" -TimeoutSec 20).daily
    $ll = [int]$d.precipitation_probability_max[0]; $que = if ($ll -ge 60) { "Lleva paraguas" } elseif ($ll -ge 25) { "Puede que llueva" } else { "No se espera lluvia" }
    return "En $($l.name), entre $([Math]::Round($d.temperature_2m_min[0])) y $([Math]::Round($d.temperature_2m_max[0])) grados. $que ($ll %)."
  } catch { return "Hoy no he podido consultar el tiempo." }
}

function Out-Periodico {
  $h = Get-Date; $dia = $h.ToString("dddd d 'de' MMMM", $Es)
  $hoy = @(Get-Content $Agenda -Encoding UTF8 | Where-Object { $_ -match '^\s*0?(\d+)/0?(\d+)\s+(.+)$' -and [int]$Matches[1] -eq $h.Day -and [int]$Matches[2] -eq $h.Month } | ForEach-Object { ($_ -replace '^\s*\d+/\d+\s+', '').Trim() })
  $com = @(Get-Content $Lista -Encoding UTF8 | Where-Object { $_.Trim() })
  $t = Get-Tiempo
  $datos = "Tiempo: $t`nAgenda de hoy: $(if ($hoy) { $hoy -join '; ' } else { 'nada apuntado' })`nFalta comprar: $(if ($com) { $com -join ', ' } else { 'nada' })"
  $txt = Ask-IA "Eres el redactor de un periodico familiar. Escribe en espanol de Espana, con humor amable, UN titular corto sobre la agenda de hoy y debajo un parrafo de 2 frases que lo resuma todo. Usa SOLO estos datos y no inventes nada mas:`n$datos`nTexto plano, sin explicaciones."
  $a = if ($hoy) { ($hoy | ForEach-Object { "- $_" }) -join "`n" } else { "- Nada apuntado" }
  $c = if ($com) { ($com | ForEach-Object { "- $_" }) -join "`n" } else { "- Nada" }
  Send-Hoja "El diario de casa" "$($Es.TextInfo.ToTitleCase($dia.Substring(0,1)) + $dia.Substring(1))`n`n$txt`n`nEL TIEMPO`n$t`n`nHOY TOCA`n$a`n`nFALTA COMPRAR`n$c" 15
}

function Get-Raiz([string]$t) {   # quita acentos y mayusculas, para comparar palabras
  $n = $t.ToLower().Normalize([Text.NormalizationForm]::FormD); return -join ($n.ToCharArray() | Where-Object { [Globalization.CharUnicodeInfo]::GetUnicodeCategory($_) -ne "NonSpacingMark" })
}
function Add-Compra([string]$Frase) {
  $f = @{ type = "object"; properties = @{ productos = @{ type = "array"; items = @{ type = "string" } } }; required = @("productos") }
  $j = Ask-IA "Frase de alguien de casa: `"$Frase`"`nHaz la lista de todos los productos que nombra la frase, tambien los que se han acabado o de los que no queda. Copia cada producto con las palabras de la frase, con su cantidad si la dice." 0 $f | ConvertFrom-Json
  $base = Get-Raiz $Frase
  # La IA se puede inventar cosas: solo entra lo que de verdad sale en tu frase
  $ok = @($j.productos | Where-Object { $_ } | ForEach-Object { $_.Trim().ToLower() -replace '^(el|la|los|las|un|una|de|no queda|no quedan|trae|compra)\s+', '' } | Where-Object { $p = $_; $w = @((Get-Raiz $p) -split '[^a-z0-9]+' | Where-Object { $_.Length -gt 2 }); $w.Count -and -not @($w | Where-Object { $base -notlike "*$_*" }).Count })
  if (-not $ok) { $ok = @($Frase.Trim()) }
  $ya = @(Get-Content $Lista -Encoding UTF8 | Where-Object { $_.Trim() })
  foreach ($p in $ok) { if ($ya -notcontains $p) { $ya += $p } }
  $ya | Set-Content $Lista -Encoding UTF8
  Write-Host "Lista: $($ya -join ', ')" -ForegroundColor Cyan
  Write-Host "Si falta algo, escribelo solo: leche"
}
function Out-Lista { $l = @(Get-Content $Lista -Encoding UTF8 | Where-Object { $_.Trim() }); if (-not $l) { Write-Host "La lista esta vacia."; return }; Send-Hoja "Lista de la compra" (($l | ForEach-Object { "[  ]  $_" }) -join "`n`n") 20 }

function Out-Ficha([string]$Nivel) {
  $f = @{ type = "object"; properties = @{ operaciones = @{ type = "array"; minItems = 10; maxItems = 10; items = @{ type = "string" } } }; required = @("operaciones") }
  $j = Ask-IA "Crea 10 operaciones de matematicas distintas para este nivel: $Nivel. Escribe solo la operacion, sin el resultado, con este formato: 7 + 5 =" 0.9 $f | ConvertFrom-Json
  $o = @($j.operaciones | ForEach-Object { ($_ -replace '=.*$', '').Trim() + " = ______" } | Select-Object -Unique)
  Send-Hoja "Ficha de mates" ("Nombre: ____________________`n`n" + ($o -join "`n`n")) 20
}

function Out-Cuento([string]$Nombre, [string]$Tema) {
  $f = @{ type = "object"; properties = @{ titulo = @{ type = "string"; maxLength = 60 }; parrafos = @{ type = "array"; minItems = 5; maxItems = 7; items = @{ type = "string" } } }; required = @("titulo", "parrafos") }
  $j = Ask-IA "Escribe un cuento en espanol de Espana para leer a un nino antes de dormir. Protagonista: $Nombre. Tema: $Tema. $Nombre es valiente y todo acaba bien. Nada que de miedo. De 5 a 7 parrafos, de 2 o 3 frases cada uno. El titulo, corto y con el nombre $Nombre." 0.7 $f | ConvertFrom-Json
  $tit = $j.titulo.Trim(); if ($tit -eq $Nombre) { $tit = "El cuento de $Nombre" }
  Send-Hoja $tit (($j.parrafos | ForEach-Object { $_.Trim() }) -join "`n`n") 17 $Portada
}

try {
  switch ($Haz) {
    "periodico" { Out-Periodico }
    "apunta" { Add-Compra $Texto }
    "lista" { Out-Lista }
    "ficha" { Out-Ficha $Texto }
    "cuento" { $q = $Texto -split "\|", 2; Out-Cuento $q[0].Trim() $q[1].Trim() }
    default {
      while ($true) {
        Write-Host "`n  IMPRESORA CON IA`n  1  Imprimir el periodico de hoy`n  2  Apuntar algo en la compra`n  3  Imprimir la lista de la compra`n  4  Ficha de mates`n  5  Cuento`n  6  Abrir mi carpeta (agenda, lista, dibujos)`n  7  $(if ($Pdf) { 'Usar la impresora' } else { 'Probar con PDF, sin gastar papel' })`n  0  Salir"
        $o = Read-Host "  Numero"
        if ($o -eq "0") { break }
        try {
        if ($o -eq "1") { if (-not (Test-Path $Ciudad)) { Read-Host "  Tu ciudad (para el tiempo)" | Set-Content $Ciudad -Encoding UTF8 }; Out-Periodico }
        elseif ($o -eq "2") { Add-Compra (Read-Host "  Escribelo como quieras (ej: no queda leche)") }
        elseif ($o -eq "3") { Out-Lista; if ((Read-Host "  Vaciar la lista? (s/n)") -eq "s") { Clear-Content $Lista } }
        elseif ($o -eq "4") { Out-Ficha (Read-Host "  Nivel (ej: sumas hasta 20, 6 anos)") }
        elseif ($o -eq "5") { $n = Read-Host "  Nombre del nino o la nina"; Out-Cuento $n (Read-Host "  De que va (ej: miedo a la oscuridad)") }
        elseif ($o -eq "6") { Invoke-Item $Carpeta }
        elseif ($o -eq "7") { $Pdf = -not $Pdf }
        } catch { Write-Host "`n  No ha salido: $($_.Exception.Message)" -ForegroundColor Yellow }
      }
    }
  }
} catch { Write-Host "`nNo ha salido: $($_.Exception.Message)" -ForegroundColor Yellow; if ($Haz -ne "menu") { exit 1 } }
