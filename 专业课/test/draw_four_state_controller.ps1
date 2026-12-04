$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$taskIntermediate='C:\Users\王长征\Desktop\考研\专业课\test'
$taskFinal='C:\Users\王长征\Documents\Codex\2026-10-09\zhe\outputs'
[System.IO.Directory]::CreateDirectory($taskFinal)|Out-Null
function Start-Figure([int]$W,[int]$H){
 $script:bm=[System.Drawing.Bitmap]::new($W,$H);$script:g=[System.Drawing.Graphics]::FromImage($bm)
 $g.Clear([System.Drawing.Color]::White);$g.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $g.TextRenderingHint=[System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
 $script:svg=[System.Collections.Generic.List[string]]::new()
 $svg.Add(('<svg xmlns="http://www.w3.org/2000/svg" width="{0}" height="{1}" viewBox="0 0 {0} {1}"><rect width="100%" height="100%" fill="white"/>' -f $W,$H))
}
function Text([string]$S,[double]$X,[double]$Y,[int]$Size=25,[string]$Color='#26344A',[bool]$Bold=$false){
 $style=if($Bold){[System.Drawing.FontStyle]::Bold}else{[System.Drawing.FontStyle]::Regular}
 $f=[System.Drawing.Font]::new('Microsoft YaHei',$Size,$style,[System.Drawing.GraphicsUnit]::Pixel)
 $b=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($Color))
 $g.DrawString($S,$f,$b,[single]$X,[single]$Y)
 $weight=if($Bold){700}else{400}
 $svg.Add(('<text x="{0}" y="{1}" font-family="Microsoft YaHei,Segoe UI,sans-serif" font-size="{2}" font-weight="{3}" fill="{4}">{5}</text>' -f $X,($Y+$Size),$Size,$weight,$Color,[System.Security.SecurityElement]::Escape($S)))
 $f.Dispose();$b.Dispose()
}
function Wire([double]$X,[double]$Y,[double]$XX,[double]$YY,[string]$Color='#26344A',[double]$Width=3){
 $p=[System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml($Color),$Width)
 $g.DrawLine($p,[single]$X,[single]$Y,[single]$XX,[single]$YY);$p.Dispose()
 $svg.Add(('<line x1="{0}" y1="{1}" x2="{2}" y2="{3}" stroke="{4}" stroke-width="{5}"/>' -f $X,$Y,$XX,$YY,$Color,$Width))
}
function Box([double]$X,[double]$Y,[double]$W,[double]$H,[string]$Fill='#F3F7FC'){
 $p=[System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml('#26344A'),3)
 $b=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($Fill))
 $g.FillRectangle($b,[single]$X,[single]$Y,[single]$W,[single]$H);$g.DrawRectangle($p,[single]$X,[single]$Y,[single]$W,[single]$H);$p.Dispose();$b.Dispose()
 $svg.Add(('<rect x="{0}" y="{1}" width="{2}" height="{3}" fill="{4}" stroke="#26344A" stroke-width="3"/>' -f $X,$Y,$W,$H,$Fill))
}
function Mux4([double]$X,[double]$Y,[string]$Name,[string[]]$Values){
 Box $X $Y 270 160
 Text $Name ($X+76) ($Y-44) 25 '#176453' $true
 Text '4选1 MUX' ($X+85) ($Y+65) 24 '#176453' $true
 for($i=0;$i -lt 4;$i++){Wire ($X-70) ($Y+20+$i*38) $X ($Y+20+$i*38);Text ('I'+$i+' = '+$Values[$i]) ($X-170) ($Y+3+$i*38) 24}
 Wire ($X+135) ($Y+160) ($X+135) ($Y+205) '#2563EB'
 Text 'S₁ S₀' ($X+90) ($Y+211) 24 '#2563EB' $true
}
function Save-Figure([string]$Name){
 $svg.Add('</svg>')
 $sp=Join-Path $taskIntermediate ($Name+'.svg');$pp=Join-Path $taskIntermediate ($Name+'.png')
 [System.IO.File]::WriteAllText($sp,($svg -join [Environment]::NewLine),[System.Text.UTF8Encoding]::new($false))
 $bm.Save($pp,[System.Drawing.Imaging.ImageFormat]::Png)
 Copy-Item -LiteralPath $sp -Destination (Join-Path $taskFinal ($Name+'.svg'))
 Copy-Item -LiteralPath $pp -Destination (Join-Path $taskFinal ($Name+'.png'))
 $g.Dispose();$bm.Dispose()
}
Start-Figure 2000 1380
Text '四状态控制器：D 触发器与数据选择器方案' 65 40 42 '#15243A' $true
Text '状态 S₁S₀：a=00，b=01，c=10，d=11；外部条件输入为 Q。' 70 112 27 '#5C6C82'
Text '全部 MUX 的地址端均接 S₁S₀；I₀、I₁、I₂、I₃ 分别在地址 00、01、10、11 被选中。' 70 158 25 '#2563EB'
Mux4 250 280 '产生 D₁' @('0','1','1','1')
Mux4 250 740 '产生 D₀' @('1','0','Q','1')
Box 820 440 300 300 '#EEF7F2'
Text '状态寄存器' 866 464 30 '#176453' $true
Text '两个上升沿 DFF' 856 510 24 '#176453'
Text 'D₁' 840 555 26
Text 'D₀' 840 647 26
Text 'S₁' 1060 555 26 '#2563EB'
Text 'S₀' 1060 647 26 '#2563EB'
Wire 520 360 700 360
Wire 700 360 700 575
Wire 700 575 820 575
Wire 520 820 720 820
Wire 720 820 720 670
Wire 720 670 820 670
Wire 1120 575 1230 575 '#2563EB'
Text 'S₁' 1240 556 27 '#2563EB' $true
Wire 1120 670 1230 670 '#2563EB'
Text 'S₀' 1240 651 27 '#2563EB' $true
Wire 915 740 915 825 '#2563EB'
Text 'CP ↑' 872 838 26 '#2563EB' $true
Wire 1040 740 1040 825 '#2563EB'
Text '复位 → 00' 1000 838 24 '#2563EB'
Mux4 1510 280 '输出 A' @('1','1','1','0')
Mux4 1510 650 '输出 B' @('0','1','0','0')
Mux4 1510 1020 '输出 C' @('0','0','1','0')
foreach($item in @(@(360,'A'),@(730,'B'),@(1100,'C'))){Wire 1780 $item[0] 1860 $item[0];Text $item[1] 1877 ($item[0]-24) 35 '#176453' $true}
Box 65 1030 1220 240 '#F8FAFD'
Text '各状态的行为' 95 1054 28 '#25344B' $true
Text '00(a)：ABC=100，下一状态 01。' 95 1100 25
Text '01(b)：ABC=110，下一状态 10。' 95 1140 25
Text '10(c)：ABC=101；Q=0 回到 10，Q=1 转到 11。' 95 1180 25
Text '11(d)：ABC=000，保持结束状态；复位后重新开始。' 95 1220 25
Text '蓝色同名信号相连；常量 0、1 接对应逻辑电平；未另加输出门电路。' 70 1320 23 '#64748B'
Save-Figure '四状态控制器_D触发器与MUX'

Start-Figure 1950 1180
Text '四状态控制器：微程序控制器方案' 65 40 42 '#15243A' $true
Text '微指令共 7 位：ABC（3 位） | Q=0 后继地址 N⁽⁰⁾（2 位） | Q=1 后继地址 N⁽¹⁾（2 位）' 70 112 26 '#5C6C82'
Box 170 340 300 230 '#EEF7F2'
Text '微地址寄存器' 198 370 30 '#176453' $true
Text 'μAR（2 位）' 228 421 27 '#176453'
Text '下一地址' 185 474 22
Text '当前地址' 360 474 22
Wire 470 450 670 450
Text '2位' 530 409 23 '#2563EB'
Box 670 300 460 330 '#F3F7FC'
Text '控制存储器 ROM' 742 327 31 '#176453' $true
Text '4 字 × 7 位' 787 382 28 '#176453'
Text '地址输入' 690 465 22
Text 'ABC' 1050 355 25
Text 'N⁽⁰⁾' 1045 475 25
Text 'N⁽¹⁾' 1045 550 25
Wire 1130 375 1450 375
Text '3位' 1240 333 23 '#2563EB'
Text 'A、B、C' 1470 352 32 '#176453' $true
Wire 1130 495 1360 495
Wire 1360 495 1360 605
Wire 1360 605 1510 605
Wire 1130 570 1280 570
Wire 1280 570 1280 695
Wire 1280 695 1510 695
Box 1510 560 230 180 '#EFF5FF'
Text '0' 1525 586 27 '#2563EB'
Text '1' 1525 676 27 '#2563EB'
Text '2选1 MUX' 1562 633 25 '#2563EB' $true
Text '2位总线选择' 1520 514 23 '#5C6C82'
Wire 1625 740 1625 810 '#2563EB'
Text '外部输入 Q' 1555 823 25 '#2563EB' $true
Wire 1740 650 1830 650
Wire 1830 650 1830 945
Wire 1830 945 90 945
Wire 90 945 90 500
Wire 90 500 170 500
Text '所选后继地址（2位）' 820 906 24 '#2563EB'
Wire 270 570 270 640 '#2563EB'
Text 'CP ↑' 226 651 26 '#2563EB' $true
Wire 395 570 395 640 '#2563EB'
Text '复位 → 00' 350 651 24 '#2563EB'
Box 65 1000 1800 112 '#F8FAFD'
Text 'Q=0：选微指令中的 N⁽⁰⁾；Q=1：选 N⁽¹⁾。下一个时钟上升沿将所选地址装入 μAR。' 90 1016 26
Text 'a、b、d 的两种后继地址相同；只有 c 的两种地址不同，因此只在 c 按 Q 分支。' 90 1062 26 '#176453'
Save-Figure '四状态控制器_微程序方案'
Write-Output '两张控制器电路图已生成，绘图源文件及中间图均在专业课test。'
