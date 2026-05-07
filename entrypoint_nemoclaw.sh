#!/bin/bash

# Clean up any residual lock files from previous runs
rm -f /tmp/.X1-lock /tmp/.X11-unix/X1

# # Start the Virtual Framebuffer (The 'Screen')
# Xvfb :1 -screen 0 1280x720x24 &
# sleep 2

# # Start the Window Manager (Allows the browser to have a window)
# fluxbox &

# # Start the VNC Server (Broadcasts the screen)
# x11vnc -display :1 -forever -shared -nopw &
# sleep 1

# Start the noVNC Proxy (Web interface for the screen)
# Start noVNC with an explicit wrap to handle modern WebSockets
# /usr/share/novnc/utils/novnc_proxy --vnc localhost:5900 --listen 6080 --web /usr/share/novnc &

# # Start your Python NemoClaw Agent
# python browser_use_service.py

sudo chown -R ubuntu:ubuntu /home/ubuntu

openshell gateway start --name nemoclaw