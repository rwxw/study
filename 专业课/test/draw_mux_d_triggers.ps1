$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$taskIntermediate='C:\Users\王长征\Desktop\考研\专业课\test'
$taskFinal='C:\Users\王长征\Documents\Codex\2026-10-09\zhe\outputs'
[System.IO.Directory]::CreateDirectory($taskFinal)|Out-Null
function Start-Figure([int]$Width,[int]$Height){
 $script:taskBitmap=[System.Drawing.Bitmap]::new($Width,$Height)
 $script:taskGraphics=[System.Drawing.Graphics]::FromImage($script:taskBitmap)
 $script:taskGraphics.Clear([System.Drawing.Color]::White)
 $script:taskGraphics.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $script:taskGraphics.TextRenderingHint=[System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
 $script:taskSvg=[System.Collections.Generic.List[string]]::new()
 $script:taskSvg.Add(('<svg xmlns="http://www.w3.org/2000/svg" width="{0}" height="{1}" viewBox="0 0 {0} {1}"><rect width="100%" height="100%" fill="white"/>' -f $Width,$Height))
}
function Text([string]$Value,[double]$X,[double]$Y,[int]$Size=24,[string]$Color='#25344B',[bool]$Bold=$false){
 $style=if($Bold){[System.Drawing.FontStyle]::Bold}else{[System.Drawing.FontStyle]::Regular}
 $font=[System.Drawing.Font]::new('Microsoft YaHei',[single]$Size,$style,[System.Drawing.GraphicsUnit]::Pixel)
 $brush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($Color))
 $taskGraphics.DrawString($Value,$font,$brush,[single]$X,[single]$Y)
 $weight=if($Bold){700}else{400}
 $taskSvg.Add(('<text x="{0}" y="{1}" font-family="Microsoft YaHei,Segoe UI,sans-serif" font-size="{2}" font-weight="{3}" fill="{4}">{5}</text>' -f $X,($Y+$Size),$Size,$weight,$Color,[System.Security.SecurityElement]::Escape($Value)))
 $font.Dispose();$brush.Dispose()
}
function Wire([double]$X1,[double]$Y1,[double]$X2,[double]$Y2,[string]$Color='#25344B',[double]$Width=2.6){
 $pen=[System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml($Color),[single]$Width)
 $taskGraphics.DrawLine($pen,[single]$X1,[single]$Y1,[single]$X2,[single]$Y2)
 $taskSvg.Add(('<line x1="{0}" y1="{1}" x2="{2}" y2="{3}" stroke="{4}" stroke-width="{5}"/>' -f $X1,$Y1,$X2,$Y2,$Color,$Width))
 $pen.Dispose()
}
function Box([double]$X,[double]$Y,[double]$W,[double]$H,[string]$Fill='#F4F7FB',[string]$Stroke='#25344B'){
 $brush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($Fill))
 $pen=[System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml($Stroke),2.6)
 $taskGraphics.FillRectangle($brush,[single]$X,[single]$Y,[single]$W,[single]$H)
 $taskGraphics.DrawRectangle($pen,[single]$X,[single]$Y,[single]$W,[single]$H)
 $taskSvg.Add(('<rect x="{0}" y="{1}" width="{2}" height="{3}" fill="{4}" stroke="{5}" stroke-width="2.6"/>' -f $X,$Y,$W,$H,$Fill,$Stroke))
 $brush.Dispose();$pen.Dispose()
}
function Dot([double]$X,[double]$Y,[string]$Color='#25344B'){
 $brush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($Color))
 $taskGraphics.FillEllipse($brush,[single]($X-4),[single]($Y-4),8,8)
 $taskSvg.Add(('<circle cx="{0}" cy="{1}" r="4" fill="{2}"/>' -f $X,$Y,$Color))
 $brush.Dispose()
}
function Shape([double]$X,[double]$Y){
 $points=[System.Drawing.PointF[]]@([System.Drawing.PointF]::new($X,$Y-25),[System.Drawing.PointF]::new($X,$Y+25),[System.Drawing.PointF]::new($X+60,$Y))
 $pen=[System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml('#25344B'),2.6)
 $brush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml('#EAF4EE'))
 $taskGraphics.FillPolygon($brush,$points);$taskGraphics.DrawPolygon($pen,$points)
 $taskSvg.Add(('<polygon points="{0},{1} {0},{2} {3},{4}" fill="#EAF4EE" stroke="#25344B" stroke-width="2.6"/>' -f $X,($Y-25),($Y+25),($X+60),$Y))
 Text '整形' ($X+4) ($Y-13) 16 '#216344'
 $pen.Dispose();$brush.Dispose()
}
function Latch([double]$X,[double]$Y,[string]$Name,[string]$Enable,[string]$OutName){
 Box $X $Y 140 140
 Text $Name ($X-13) ($Y-94) 27 '#25344B' $true
 Text '0' ($X+13) ($Y+20) 23
 Text '1' ($X+13) ($Y+90) 23
 Text 'MUX' ($X+52) ($Y+55) 25 '#25344B' $true
 Wire ($X+140) ($Y+70) ($X+185) ($Y+70)
 Shape ($X+185) ($Y+70)
 Wire ($X+245) ($Y+70) ($X+290) ($Y+70)
 Dot ($X+290) ($Y+70)
 Wire ($X+290) ($Y+70) ($X+290) ($Y-30)
 Wire ($X+290) ($Y-30) ($X-30) ($Y-30)
 Wire ($X-30) ($Y-30) ($X-30) ($Y+35)
 Wire ($X-30) ($Y+35) $X ($Y+35)
 Text '保持反馈' ($X+62) ($Y-62) 19 '#66758B'
 Text $OutName ($X+303) ($Y+40) 23 '#25344B' $true
 Wire ($X+70) ($Y+140) ($X+70) ($Y+190) '#2563EB'
 Text 'S' ($X+78) ($Y+146) 18 '#2563EB'
 Text $Enable ($X+40) ($Y+195) 25 '#2563EB' $true
}
function Clock-Inverter([double]$X,[double]$Y){
 Text '只用 MUX 产生反相时钟' ($X-70) ($Y-90) 24 '#2563EB' $true
 Box $X $Y 140 140 '#EFF5FF' '#2563EB'
 Text '0' ($X+13) ($Y+20) 23 '#2563EB'
 Text '1' ($X+13) ($Y+90) 23 '#2563EB'
 Text 'MUX' ($X+52) ($Y+55) 25 '#2563EB' $true
 Wire ($X-60) ($Y+35) $X ($Y+35) '#2563EB'
 Wire ($X-60) ($Y+105) $X ($Y+105) '#2563EB'
 Text '1' ($X-87) ($Y+19) 25 '#2563EB'
 Text '0' ($X-87) ($Y+89) 25 '#2563EB'
 Wire ($X+140) ($Y+70) ($X+210) ($Y+70) '#2563EB'
 Text 'CPn' ($X+220) ($Y+51) 27 '#2563EB' $true
 Wire ($X+70) ($Y+140) ($X+70) ($Y+190) '#2563EB'
 Text 'CP' ($X+49) ($Y+196) 25 '#2563EB' $true
}
function Save-Figure([string]$Name){
 $taskSvg.Add('</svg>')
 $svgPath=Join-Path $taskIntermediate ($Name+'.svg')
 $pngPath=Join-Path $taskIntermediate ($Name+'.png')
 [System.IO.File]::WriteAllText($svgPath,($taskSvg -join [Environment]::NewLine),[System.Text.UTF8Encoding]::new($false))
 $taskBitmap.Save($pngPath,[System.Drawing.Imaging.ImageFormat]::Png)
 Copy-Item -LiteralPath $svgPath -Destination (Join-Path $taskFinal ($Name+'.svg'))
 Copy-Item -LiteralPath $pngPath -Destination (Join-Path $taskFinal ($Name+'.png'))
 $taskGraphics.Dispose();$taskBitmap.Dispose()
}

Start-Figure 1850 900
Text '第 1 问：上升沿触发的主从型 D 触发器' 65 38 40 '#15243A' $true
Text '每个锁存器均按题图展开：MUX 的 0 端接自身反馈，1 端接待保存的数据。' 68 108 25 '#56667C'
Latch 220 310 '主锁存器 L_M' 'CPn' 'Q_M'
Latch 740 310 '从锁存器 L_S' 'CP' 'Q'
Wire 80 415 220 415
Text 'D' 72 373 30 '#25344B' $true
Wire 510 380 630 380
Wire 630 380 630 415
Wire 630 415 740 415
Wire 1030 380 1130 380
Text '输出 Q' 1040 408 25 '#25344B'
Clock-Inverter 1370 310
Box 65 640 1710 170 '#F7F9FC' '#D5DEEA'
Text 'CP = 0：主级接收 D，从级保持原输出。' 92 659 27
Text 'CP = 1：主级保持，从级接收主级已经保存的数据；后续 D 的变化被主级隔开。' 92 704 27
Text '结果：Q 在 CP 上升沿更新。' 92 752 27 '#17604C' $true
Text 'CPn = NOT(CP)。蓝色同名信号应相连；整形器沿用题图的同相模型。' 68 838 22 '#64748B'
Save-Figure 'MUX_上升沿主从D触发器'

Start-Figure 2200 1260
Text '第 2 问：上升沿、下降沿均触发的主从型 D 触发器' 65 35 42 '#15243A' $true
Text '两条支路共用 D；每条支路都是主从结构，最后按 CP 电平选择刚完成采样的一路。' 68 105 26 '#56667C'
Text '上升沿支路：低电平主级接收，高电平从级接收' 200 145 27 '#17604C' $true
Text '下降沿支路：高电平主级接收，低电平从级接收' 200 595 27 '#7C3AED' $true
Latch 260 280 '主级 M↑' 'CPn' 'M↑'
Latch 800 280 '从级 S↑' 'CP' 'Q↑'
Latch 260 730 '主级 M↓' 'CP' 'M↓'
Latch 800 730 '从级 S↓' 'CPn' 'Q↓'
Wire 45 610 115 610
Text 'D' 44 565 32 '#25344B' $true
Wire 115 385 115 835
Dot 115 610
Wire 115 385 260 385
Wire 115 835 260 835
foreach($y in @(280,730)){
 Wire 550 ($y+70) 680 ($y+70)
 Wire 680 ($y+70) 680 ($y+105)
 Wire 680 ($y+105) 800 ($y+105)
}
Wire 1090 350 1320 350
Wire 1320 350 1320 500
Wire 1320 500 1580 500
Wire 1090 800 1380 800
Wire 1380 800 1380 590
Wire 1380 590 1580 590
Text '输出选择：CP=1 选 Q↑，CP=0 选 Q↓' 1375 390 25 '#2563EB' $true
Box 1580 455 140 180 '#EFF5FF' '#2563EB'
Text '1' 1593 483 26 '#2563EB' $true
Text '0' 1593 573 26 '#2563EB' $true
Text 'MUX' 1633 530 25 '#2563EB' $true
Wire 1650 635 1650 691 '#2563EB'
Text 'CP' 1627 700 27 '#2563EB' $true
Wire 1720 545 1770 545
Shape 1770 545
Wire 1830 545 1940 545
Text 'Q' 1954 524 37 '#17604C' $true
Clock-Inverter 1760 830
Box 65 1055 2060 126 '#F7F9FC' '#D5DEEA'
Text '上升沿：上支路更新 Q↑，输出 MUX 选择 Q↑。下降沿：下支路更新 Q↓，输出 MUX 选择 Q↓。' 90 1070 26
Text '两个边沿之间，选中的支路保持该次采样结果，所以外部 D 的变化不会直通输出。' 90 1121 26 '#17604C' $true
Text 'CPn = NOT(CP)。所有蓝色同名信号相连；最终 MUX 的上端标 1、下端标 0，以图中编号为准。' 68 1202 22 '#64748B'
Save-Figure 'MUX_双边沿主从D触发器'
Write-Output '两问的PNG与SVG均已生成。所有绘图源文件和中间图保存在专业课test文件夹。'
