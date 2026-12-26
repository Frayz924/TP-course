from views.gui_view import GuiView
from presenter.presenter import Presenter

if __name__ == "__main__":
    view = GuiView(None)
    presenter = Presenter(view)
    view.presenter = presenter
    view.mainloop()