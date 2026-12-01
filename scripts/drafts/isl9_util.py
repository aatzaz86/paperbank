def M(ch, q, o, a, page=0):
    return dict(kind="mcq", ch=ch, sec=str(ch), page=page, q=q, o=o, a=a, why="")

def S(kind, ch, q, ans, page=0, **kw):
    d = dict(kind=kind, ch=ch, sec=str(ch), page=page, q=q, ans=ans); d.update(kw); return d
