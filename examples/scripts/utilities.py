def human_readable(size):
    for unit in ["B","KB","MB","GB","TB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        else:
            size /=1024
            
    return f"{size:.2f} PB"