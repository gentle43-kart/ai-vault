Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SelectVoice('Microsoft Heami Desktop')
$fmt = New-Object System.Speech.AudioFormat.SpeechAudioFormatInfo(22050, [System.Speech.AudioFormat.AudioBitsPerSample]::Sixteen, [System.Speech.AudioFormat.AudioChannel]::Mono)
$items = @{ 'a1'='음성 코드는 삼, 칠, 일, 오 입니다.'; 'a2'='오늘 서울에는 비가 옵니다.'; 'a3'='첫째, 사과를 주문합니다.'; 'a4'='둘째, 바나나를 주문합니다.' }
foreach ($k in $items.Keys) { $s.SetOutputToWaveFile("$PSScriptRoot\$k.wav", $fmt); if ($k -eq 'a4') { $s.Rate = 2 } else { $s.Rate = 0 }; $s.Speak($items[$k]) }
$s.SetOutputToNull()
