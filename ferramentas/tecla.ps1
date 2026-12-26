param([string]$teclas, [string]$nome, [int]$espera=2)
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System; using System.Runtime.InteropServices;
public class K { [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h); [DllImport("user32.dll")] public static extern IntPtr GetForegroundWindow();
 [DllImport("user32.dll")] public static extern void keybd_event(byte v, byte s, uint f, UIntPtr e);
 [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint f);
 [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h, out R r); public struct R { public int L,T,Ri,B; } }
'@
$g=Get-Process Ben10 -ErrorAction Stop; $h=$g.MainWindowHandle
function Frente { if([K]::GetForegroundWindow() -eq $h){return $true}; [K]::SetForegroundWindow($h)|Out-Null; Start-Sleep -Milliseconds 300; return ([K]::GetForegroundWindow() -eq $h) }
$map=@{sp=0x20;esc=0x1B;up=0x26;down=0x28;left=0x25;right=0x27;ent=0x0D;s=0x53;d=0x44;e=0x45;f=0x46;c=0x43;tab=0x09}
foreach($t in ($teclas -split ' ')){ if($t -eq ''){continue}
  if($t -like 'z*'){ Start-Sleep -Milliseconds ([int]$t.Substring(1)); continue }
  $ms=90; if($t -match '^(\w+)\*(\d+)$'){ $t=$matches[1]; $ms=[int]$matches[2] }
  if($t -like 'x*'){ $v=[Convert]::ToInt32($t.Substring(1),16) } else { $v=$map[$t] }
  if(-not (Frente)){ Write-Output "ABORTADO: jogo nao esta na frente"; exit 1 }
  [K]::keybd_event([byte]$v,0,0,[UIntPtr]::Zero)
  $fim=(Get-Date).AddMilliseconds($ms); while((Get-Date) -lt $fim){ Start-Sleep -Milliseconds 40; if([K]::GetForegroundWindow() -ne $h){ break } }
  [K]::keybd_event([byte]$v,0,2,[UIntPtr]::Zero); Start-Sleep -Milliseconds 300 }
Start-Sleep $espera
$r=New-Object K+R; [K]::GetClientRect($h,[ref]$r)|Out-Null
$b=New-Object Drawing.Bitmap ($r.Ri+16),($r.B+40); $gr=[Drawing.Graphics]::FromImage($b); $dc=$gr.GetHdc(); [K]::PrintWindow($h,$dc,2)|Out-Null; $gr.ReleaseHdc($dc)
$b.Save("$PSScriptRoot\..\teste\$nome.png")
