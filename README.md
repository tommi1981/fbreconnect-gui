# fbreconnect-gui
**FRITZ!Box - Reconnect via GUI (headless)**
===============================================
[Falls der Weg über TR064 nicht funktioniert!]
-----
Funktioniert mit FRITZ!OS 8.20 (Deutsch)
#####

1.

download the repository

2. 

docker build -t fritz-reconnect-gui .

3. 

docker run --rm --net=host \
  -v /etc/localtime:/etc/localtime:ro \
  -v /path to/fb-reconnect:/app/debug \
  -e FB_USER=<username> \
  -e FB_PASS=<passwort> \
  -e FB_URL=http://<ip or fritz.box> \
  fritz-reconnect-gui
