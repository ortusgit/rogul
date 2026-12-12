B=https://elevenlabsusercontent.com/database/workspace/a8f1fa75f4b24fe0b1d75000f77368a8/content_generation
dl(){ curl -sf -o raw/adegan-$1.mp3 "$B/$2/content.mp3?Expires=1797040800&KeyName=assets-cdn-key-1&Signature=$3" && echo ok $1 || echo FAIL $1; }
