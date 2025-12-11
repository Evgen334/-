def square(side):
   
    area = side * side
    
    if not isinstance(side, int):
        area = int(area) + (area > int(area))
    
    return area