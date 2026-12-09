player.ui (made in qt designer) controls basic layout, compile to ui_main.py.
Anything more complex that Qt designer can't directly handle goes into fancy_widgets.py,
write here because any changes to ui_main.py will be overwritten if you change player.ui and recompile.

Check that you have Pyside6 installed:
pip install pyside6 

(launch from terminal so you don't have to make an account)
pyside6-designer

and then we compile with pyside6-uic:

pyside6-uic .\player.ui -o ui_main.py
^^ run this again if you change anything again in qt designer so it updates.


Packages to credit:
python-mpv package
Pyside6 

WINDOWS USERS PAY ATTENTION
You need to install libmpv-2.dll for this to work. It is too large for github to store. 
There is a zip file you can unpack, it needs to be in the root directory (same directory as main.py)


You can install most up-to-date release here:
https://github.com/mpv-player/mpv/releases




