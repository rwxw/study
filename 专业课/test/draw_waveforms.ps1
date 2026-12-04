$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$taskIntermediate = 'C:\Users\王长征\Desktop\考研\专业课\test'
$taskFinal = 'C:\Users\王长征\Documents\Codex\2026-10-09\zhe\outputs'
[System.IO.Directory]::CreateDirectory($taskFinal) | Out-Null
$taskWidth=1600; $taskHeight=1000
$taskBitmap=[System.Drawing.Bitmap]::new($taskWidth,$taskHeight)
$taskGraphics=[System.Drawing.Graphics]::FromImage($taskBitmap)
$taskGraphics.Clear([System.Drawing.Color]::White)
$taskGraphics.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$taskGraphics.TextRenderingHint=[System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$taskSvg=[System.Collections.Generic.List[string]]::new()
$taskSvg.Add('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000"><rect width="1600" height="1000" fill="white"/>')
function Draw-TaskLine([double]$X1,[double]$Y1,[double]$X2,[double]$Y2,[string]$Color='#D8DEE8',[double]$Width=1,[bool]$Dashed=$false) {
    $taskPen=[System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml($Color),[single]$Width)
    if($Dashed){$taskPen.DashStyle=[System.Drawing.Drawing2D.DashStyle]::Dash}
    $taskGraphics.DrawLine($taskPen,[single]$X1,[single]$Y1,[single]$X2,[single]$Y2)
    $taskDash=if($Dashed){' stroke-dasharray="6 6"'}else{''}
    $taskSvg.Add(('<line x1="{0}" y1="{1}" x2="{2}" y2="{3}" stroke="{4}" stroke-width="{5}"{6}/>' -f $X1,$Y1,$X2,$Y2,$Color,$Width,$taskDash))
    $taskPen.Dispose()
}
function Draw-TaskText([string]$Text,[double]$X,[double]$Y,[int]$Size=24,[string]$Color='#263449',[bool]$Bold=$false) {
    $taskStyle=if($Bold){[System.Drawing.FontStyle]::Bold}else{[System.Drawing.FontStyle]::Regular}
    $taskFont=[System.Drawing.Font]::new('Microsoft YaHei',[single]$Size,$taskStyle,[System.Drawing.GraphicsUnit]::Pixel)
    $taskBrush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($Color))
    $taskGraphics.DrawString($Text,$taskFont,$taskBrush,[single]$X,[single]$Y)
    $taskWeight=if($Bold){'700'}else{'400'}
    $taskEscaped=[System.Security.SecurityElement]::Escape($Text)
    $taskSvg.Add(('<text x="{0}" y="{1}" font-family="Microsoft YaHei,Segoe UI,sans-serif" font-size="{2}" font-weight="{3}" fill="{4}">{5}</text>' -f $X,($Y+$Size),$Size,$taskWeight,$Color,$taskEscaped))
    $taskFont.Dispose();$taskBrush.Dispose()
}
function Draw-TaskRect([double]$X,[double]$Y,[double]$W,[double]$H,[string]$Color) {
    $taskBrush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($Color))
    $taskGraphics.FillRectangle($taskBrush,[single]$X,[single]$Y,[single]$W,[single]$H)
    $taskSvg.Add(('<rect x="{0}" y="{1}" width="{2}" height="{3}" fill="{4}"/>' -f $X,$Y,$W,$H,$Color))
    $taskBrush.Dispose()
}
$taskOrigin=155.0;$taskScale=176.0;$taskEnd=7.5
function Task-X([double]$Time){ return $taskOrigin+$taskScale*$Time }
Draw-TaskText 'Q₁、Q₂、Z 与时钟对齐波形' 65 38 38 '#15243A' $true
Draw-TaskText 'D₁ = Q₂ 的反相    ·    D₂ = Q₁    ·    Z = NOT(CLK AND Q₁)' 68 100 25 '#526176'
Draw-TaskText '初态 Q₁Q₂ = 00；D 触发器在公共时钟 CLK 的上升沿更新。' 68 143 24 '#526176'
for($j=1;$j -le 14;$j++){
    $taskX=Task-X ($j/2.0)
    $taskIsRising=($j%2 -eq 1)
    $taskGridColor=if($taskIsRising){'#C8D3E4'}else{'#E8ECF2'}
    Draw-TaskLine $taskX 230 $taskX 690 $taskGridColor 1 $true
    if($taskIsRising){Draw-TaskText ("↑"+[string](($j+1)/2)) ($taskX-14) 194 19 '#526176'}
}
$taskRows=@(
    @{Name='CLK';High=250.0;Low=300.0;Color='#2563EB'},
    @{Name='Q₁';High=370.0;Low=420.0;Color='#7C3AED'},
    @{Name='Q₂';High=490.0;Low=540.0;Color='#008577'},
    @{Name='Z';High=610.0;Low=660.0;Color='#C66A15'}
)
$taskSamples=[System.Collections.Generic.List[object]]::new()
$taskA=0;$taskB=0;$taskClock=0
$taskSamples.Add(@{Time=0.0;Values=@(0,0,0,1);State='00'})
for($j=1;$j -le 14;$j++){
    $taskClock=if($j%2 -eq 1){1}else{0}
    if($taskClock -eq 1){
        $taskOldA=$taskA
        $taskA=1-$taskB
        $taskB=$taskOldA
    }
    $taskZ=1-($taskClock*$taskA)
    $taskSamples.Add(@{Time=$j/2.0;Values=@($taskClock,$taskA,$taskB,$taskZ);State=("$taskA$taskB")})
}
for($r=0;$r -lt 4;$r++){
    $taskRow=$taskRows[$r]
    Draw-TaskText $taskRow.Name 53 ($taskRow.High+8) 29 $taskRow.Color $true
    Draw-TaskText '1' 119 ($taskRow.High-13) 18 '#8390A1'
    Draw-TaskText '0' 119 ($taskRow.Low-13) 18 '#8390A1'
    Draw-TaskLine $taskOrigin $taskRow.Low (Task-X $taskEnd) $taskRow.Low '#DEE4EE' 1
    for($i=0;$i -lt $taskSamples.Count;$i++){
        $taskSample=$taskSamples[$i]
        $taskT1=$taskSample.Time
        $taskT2=if($i+1 -lt $taskSamples.Count){$taskSamples[$i+1].Time}else{$taskEnd}
        $taskY=if($taskSample.Values[$r] -eq 1){$taskRow.High}else{$taskRow.Low}
        if($i -gt 0){
            $taskYOld=if($taskSamples[$i-1].Values[$r] -eq 1){$taskRow.High}else{$taskRow.Low}
            if($taskYOld -ne $taskY){Draw-TaskLine (Task-X $taskT1) $taskYOld (Task-X $taskT1) $taskY $taskRow.Color 3}
        }
        Draw-TaskLine (Task-X $taskT1) $taskY (Task-X $taskT2) $taskY $taskRow.Color 3
    }
}
Draw-TaskLine $taskOrigin 710 (Task-X $taskEnd) 710 '#64748B' 1.4
for($j=0;$j -le 15;$j++){
    $taskX=Task-X ($j/2.0)
    Draw-TaskLine $taskX 706 $taskX 716 '#64748B' 1
    $taskLabel=if($j -eq 0){'0'}elseif($j%2 -eq 0){([string]($j/2))+'T'}else{([string]($j/2.0))+'T'}
    Draw-TaskText $taskLabel ($taskX-19) 725 17 '#526176'
}
Draw-TaskText 't' 1517 698 23 '#526176'
Draw-TaskText 'LED亮' 48 771 23 '#B93D4B' $true
foreach($taskInterval in @(@(0.5,1.0),@(1.5,2.0),@(4.5,5.0),@(5.5,6.0))){
    Draw-TaskRect (Task-X $taskInterval[0]) 780 (($taskInterval[1]-$taskInterval[0])*$taskScale) 15 '#DF5B68'
}
Draw-TaskText '上升沿后的状态：00 → 10 → 11 → 01 → 00 → 10 → 11 → 01 …' 68 840 24 '#263449'
Draw-TaskText '绘图约定：CLK 取反相器后、两个触发器的公共时钟端；忽略门与触发器的传播延时。' 68 895 20 '#64748B'
Draw-TaskText 'Z = 0 时 LED 亮；红色短条标出了发光区间。T 为 CLK 的一个周期。' 68 930 20 '#64748B'
$taskSvg.Add('</svg>')
$taskSvgPath=Join-Path $taskIntermediate '彩灯控制波形.svg'
[System.IO.File]::WriteAllText($taskSvgPath,($taskSvg -join [Environment]::NewLine),[System.Text.UTF8Encoding]::new($false))
$taskBitmap.Save((Join-Path $taskIntermediate '彩灯控制波形.png'),[System.Drawing.Imaging.ImageFormat]::Png)
$taskSamples | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $taskIntermediate '波形逐拍数据.json') -Encoding utf8
Copy-Item -LiteralPath $taskSvgPath -Destination (Join-Path $taskFinal '彩灯控制波形.svg')
Copy-Item -LiteralPath (Join-Path $taskIntermediate '彩灯控制波形.png') -Destination (Join-Path $taskFinal '彩灯控制波形.png')
$taskGraphics.Dispose();$taskBitmap.Dispose()
Write-Output ('已生成：'+(Join-Path $taskFinal '彩灯控制波形.png'))
Write-Output ('中间文件：'+$taskIntermediate)
