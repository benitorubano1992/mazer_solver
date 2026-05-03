from geometry import Line,Point
from window import Window
WHITE_COLOR ="#d9d9d9"
class Cell():
    def __init__(self,wind:Window=None):
        self.has_left_wall = True
        self.has_right_wall=True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__x2 = -1
        self.__y1=-1
        self.__y2 = -1
        self.__win = wind
        self.visited = False
    def draw(self,x1: int, y1: int, x2: int, y2: int):
        if self.__win is None:
            return
        self.__x1 = x1
        self.__x2 = x2
        self.__y1 = y1
        self.__y2 = y2
        
        
        line_left = Line(p1=Point(x1,y1),p2=Point(x1,y2))
        self.__win.draw_line(line_left,None if self.has_left_wall else WHITE_COLOR)
            #line_left.draw(self.__win.__canvas)
        
        line_top = Line(Point(x1,y1),Point(x2,y1))
        self.__win.draw_line(line_top,None if self.has_top_wall else WHITE_COLOR)
            #line_top.draw(self.__win.__canvas)
      
        line_right = Line(Point(x2,y1),Point(x2,y2))
            #line_right.draw(self.__win.__canvas)
        self.__win.draw_line(line_right,None if self.has_right_wall else WHITE_COLOR)
      
        line_bottom = Line(Point(x1,y2),Point(x2,y2))
            #line_bottom.draw(self.__win.__canvas)
        self.__win.draw_line(line_bottom,None if self.has_bottom_wall else WHITE_COLOR)
    def __find_centre_point(self)->Point:
        x = (self.__x1 + self.__x2) // 2
        y = (self.__y1 + self.__y2) // 2
        return Point(x,y)
    def draw_move(self, to_cell, undo=False):
        if self.__win is None:
            return
        if not isinstance(to_cell,Cell):
            raise ValueError("to cell has to bell a cell")
        default_color = "red"
        if undo:
            default_color = "gray"
        
        center_self_cell = self.__find_centre_point()
        center_other_cell = to_cell.__find_centre_point()
        self.__win.draw_line(Line(center_self_cell,center_other_cell),default_color)
         