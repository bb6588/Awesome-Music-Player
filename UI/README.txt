I'll explain more later but basically I edit the basic layout using qt designer.
Check that you have Pyside6 installed:
pip install pyside6 

(launch from terminal so you don't have to make an account)
python -m PySide6.designer

and then we compile with pyside6-uic:

pyside6-uic .\player.ui -o compiled-ui.py
^^ run this again if you change anything again in qt designer so it updates.


Packages to credit:
python-mpv package
Pyside6 

WINDOWS USERS PAY ATTENTION
You need to install libmpv-2.dll for this to work. It is too large for github to store. 
There is a zip file you can unpack, it needs to be in the root directory (same directory as main.py)


You can install most up-to-date release here:
https://github.com/mpv-player/mpv/releases




