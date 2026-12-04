$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$taskIntermediate='C:\Users\王长征\Desktop\考研\专业课\test'
$taskFinal='C:\Users\王长征\Documents\Codex\2026-10-09\zhe\outputs'
[System.IO.Directory]::CreateDirectory($taskFinal)|Out-Null
$taskData=ConvertFrom-Json -InputObject '{"J2":[["0","0","1","0"],["X","X","X","X"],["X","X","X","X"],["0","0","1","0"]],"K2":[["X","X","X","X"],["0","1","X","X"],["0","0","1","0"],["X","X","X","X"]],"J1":[["0","1","X","X"],["0","0","X","X"],["0","1","X","X"],["0","1","X","X"]],"K1":[["X","X","1","0"],["X","X","X","X"],["X","X","1","0"],["X","X","1","0"]],"J0":[["1","X","X","1"],["1","X","X","X"],["1","X","X","1"],["1","X","X","1"]],"K0":[["X","1","1","X"],["X","1","X","X"],["X","1","1","X"],["X","1","1","X"]]}'
function Start-Figure {
 $script:bm=[System.Drawing.Bitmap]::new(1950,830)
 $script:g=[System.Drawing.Graphics]::FromImage($bm)
 $g.Clear([System.Drawing.Color]::White)
 $g.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $g.TextRenderingHint=[System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
 $script:svg=[System.Collections.Generic.List[string]]::new()
 $svg.Add('<svg xmlns="http://www.w3.org/2000/svg" width="1950" height="830" viewBox="0 0 1950 830"><rect width="1950" height="830" fill="white"/>')
}
function Txt([string]$S,[double]$X,[double]$Y,[int]$Size=25,[string]$Color='#25344B',[bool]$Bold=$false) {
 $style=if($Bold){[System.Drawing.FontStyle]::Bold}else{[System.Drawing.FontStyle]::Regular}
 $f=[System.Drawing.Font]::new('Microsoft YaHei',$Size,$style,[System.Drawing.GraphicsUnit]::Pixel)
 $brush=[System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml($Color))
 $g.DrawString($S,$f,$brush,[single]$X,[single]$Y)
 $weight=if($Bold){700}else{400}
 $svg.Add(('<text x="{0}" y="{1}" font-family="Microsoft YaHei,Segoe UI,sans-serif" font-size="{2}" font-weight="{3}" fill="{4}">{5}</text>' -f $X,($Y+$Size),$Size,$weight,$Color,[System.Security.SecurityElement]::Escape($S)))
 $f.Dispose();$brush.Dispose()
}
function Line([double]$X,[double]$Y,[double]$XX,[double]$YY,[string]$Color='#BCC6D4',[double]$Width=1.5) {
 $p=[System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml($Color),$Width)
 $g.DrawLine($p,[single]$X,[single]$Y,[single]$XX,[single]$YY);$p.Dispose()
 $svg.Add(('<line x1="{0}" y1="{1}" x2="{2}" y2="{3}" stroke="{4}" stroke-width="{5}"/>' -f $X,$Y,$XX,$YY,$Color,$Width))
}
function Ring([double]$X,[double]$Y,[double]$W,[double]$H,[string]$Color) {
 $radius=22
 $path=[System.Drawing.Drawing2D.GraphicsPath]::new()
 $path.AddArc([single]$X,[single]$Y,$radius,$radius,180,90)
 $path.AddArc([single]($X+$W-$radius),[single]$Y,$radius,$radius,270,90)
 $path.AddArc([single]($X+$W-$radius),[single]($Y+$H-$radius),$radius,$radius,0,90)
 $path.AddArc([single]$X,[single]($Y+$H-$radius),$radius,$radius,90,90)
 $path.CloseFigure()
 $p=[System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml($Color),3.4)
 $g.DrawPath($p,$path);$p.Dispose();$path.Dispose()
 $svg.Add(('<rect x="{0}" y="{1}" width="{2}" height="{3}" rx="11" fill="none" stroke="{4}" stroke-width="3.4"/>' -f $X,$Y,$W,$H,$Color))
}
function Map([string]$Key,[double]$X,[string]$Label,[string]$Formula,[string]$Hint) {
 $Y=260;$CW=140;$CH=90
 Txt $Label ($X+224) 140 34 '#162A43' $true
 Txt 'Q₁Q₀' ($X+232) 188 24 '#52647D'
 Txt 'MQ₂' ($X-106) 219 24 '#52647D'
 $gray=@('00','01','11','10')
 for($i=0;$i -lt 4;$i++){
  Txt $gray[$i] ($X+$CW*$i+50) 218 29 '#52647D'
  Txt $gray[$i] ($X-85) ($Y+$CH*$i+26) 29 '#52647D'
 }
 for($i=0;$i -le 4;$i++){
  Line $X ($Y+$i*$CH) ($X+4*$CW) ($Y+$i*$CH)
  Line ($X+$i*$CW) $Y ($X+$i*$CW) ($Y+4*$CH)
 }
 $values=$taskData.$Key
 for($r=0;$r -lt 4;$r++){for($c=0;$c -lt 4;$c++){
  $value=[string]$values[$r][$c]
  $color=if($value -eq 'X'){'#8C98A9'}else{'#1E2D43'}
  Txt $value ($X+$c*$CW+56) ($Y+$r*$CH+20) 37 $color ($value -eq '1')
 }}
 $blue='#2563EB';$orange='#DA751C'
 switch($Key) {
  'J2' {Ring ($X+2*$CW+8) ($Y+8) ($CW-16) (4*$CH-16) $blue}
  'K2' {
   Ring ($X+$CW+7) ($Y+7) (2*$CW-14) (2*$CH-14) $blue
   Ring ($X+2*$CW+17) ($Y+17) ($CW-34) (4*$CH-34) $orange
  }
  'J1' {
   Ring ($X+$CW+7) ($Y+7) (2*$CW-14) ($CH-14) $blue
   Ring ($X+$CW+7) ($Y+3*$CH+7) (2*$CW-14) ($CH-14) $blue
   Ring ($X+$CW+17) ($Y+2*$CH+17) (2*$CW-34) (2*$CH-34) $orange
  }
  'K1' {Ring ($X+$CW+8) ($Y+8) (2*$CW-16) (4*$CH-16) $blue}
  'J0' {Ring ($X+8) ($Y+8) (4*$CW-16) (4*$CH-16) $blue}
  'K0' {Ring ($X+8) ($Y+8) (4*$CW-16) (4*$CH-16) $blue}
 }
 Txt $Formula ($X-82) 648 30 '#153C6A' $true
 Txt $Hint ($X-82) 703 23 '#617189'
}
function Save([string]$Name){
 $svg.Add('</svg>')
 $sp=Join-Path $taskIntermediate ($Name+'.svg');$pp=Join-Path $taskIntermediate ($Name+'.png')
 [System.IO.File]::WriteAllText($sp,($svg -join [Environment]::NewLine),[System.Text.UTF8Encoding]::new($false))
 $bm.Save($pp,[System.Drawing.Imaging.ImageFormat]::Png)
 Copy-Item -LiteralPath $sp -Destination (Join-Path $taskFinal ($Name+'.svg'))
 Copy-Item -LiteralPath $pp -Destination (Join-Path $taskFinal ($Name+'.png'))
 $g.Dispose();$bm.Dispose()
}
function Header([string]$Title) {
 Txt $Title 65 33 38 '#15243A' $true
 Txt '状态编码：Q₂Q₁Q₀。行与列均用格雷码 00、01、11、10；X 为无关项，撇号表示取反。' 70 96 24 '#52647D'
}
function Footer {
 Txt 'M=0：000→001→010→011→100→101→000；110、111 未使用。M=1：000～111 循环。' 70 776 22 '#64748B'
}
Start-Figure
Header '最高位触发器：J₂、K₂ 卡诺图'
Map 'J2' 220 'J₂' 'J₂ = Q₁Q₀' '蓝圈：Q₁=1、Q₀=1；M、Q₂ 消去。'
Map 'K2' 1190 'K₂' "K₂ = M'Q₀ + Q₁Q₀" "蓝圈：M'Q₀；橙圈：Q₁Q₀。"
Footer
Save '六八进制计数器_J2_K2卡诺图'
Start-Figure
Header '中间位触发器：J₁、K₁ 卡诺图'
Map 'J1' 220 'J₁' "J₁ = Q₂'Q₀ + MQ₀" "蓝色上下两段是同一个跨界圈：Q₂'Q₀；橙圈：MQ₀。"
Map 'K1' 1190 'K₁' 'K₁ = Q₀' '蓝圈：Q₀=1；M、Q₂、Q₁ 消去。'
Footer
Save '六八进制计数器_J1_K1卡诺图'
Start-Figure
Header '最低位触发器：J₀、K₀ 卡诺图'
Map 'J0' 220 'J₀' 'J₀ = 1' '没有必填的 0；借助 X，将全部 16 格圈成一组。'
Map 'K0' 1190 'K₀' 'K₀ = 1' '没有必填的 0；借助 X，将全部 16 格圈成一组。'
Footer
Save '六八进制计数器_J0_K0卡诺图'
Write-Output '六张JK卡诺图已分为三组导出PNG、SVG，源文件及中间图均保存在专业课test。'
