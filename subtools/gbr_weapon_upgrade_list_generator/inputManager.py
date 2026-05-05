import pygame


class Store():
    def __init__(self):
        self._keys: dict = {}
        self._buttons: dict = {}
        self._keys_clicked: list = []
        self._buttons_clicked: list = []
        self._mouse_wheel_y: int = 0
        self._wheel_moved = False

class InputReader():
    def __init__(self, store: Store):
        self.store = store
    
    def getButton(self, button: int):
        if self.store._buttons.get(button) is None:
            return False
        return self.store._buttons[button]
    
    def getKey(self, key: int):
        if self.store._keys.get(key) is None:
            return False
        return self.store._keys[key]
    
    def get_mouse_pos(self):
        return pygame.mouse.get_pos()
    
    def get_mouse_wheel_y(self) -> int:
        return self.store._mouse_wheel_y

    def is_wheel_moved(self) -> bool:
        return self.store._wheel_moved

    def is_key_clicked(self, key: int) -> bool:
        return key in self.store._keys_clicked
    
    def is_button_clicked(self, button: int) -> bool:
        return button in self.store._buttons_clicked

class InputReciever:
    def __init__(self, store: Store):
        self.store = store
        
    def flush_clicked_buttons(self):
        self.store._keys_clicked.clear()
        self.store._buttons_clicked.clear()
        self.store._mouse_wheel_y = 0
        self.store._wheel_moved = False
    
    def onMouseUp(self, button: int):
        self.store._buttons[button] = False
    
    def onMouseDown(self, button: int):
        self.store._buttons[button] = True
        self.store._buttons_clicked.append(button)
    
    def onKeyUp(self, key: int):
        self.store._keys[key] = False
        
    def onKeyDown(self, key: int):
        self.store._keys[key] = True
        self.store._keys_clicked.append(key)
    
    def onMouseWheel(self, y: int):
        self.store._mouse_wheel_y = y
        self.store._wheel_moved = True

_store = Store()
reader = InputReader(_store)
reciever = InputReciever(_store)