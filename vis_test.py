import visdom

# 创建 Visdom 客户端
vis = visdom.Visdom(env='main',port=8097, server='http://localhost')

# 定义直线的 x 和 y 坐标
x = [1, 2, 3, 4, 5]
y = [1, 3, 2, 4, 5]

# 绘制直线
line = vis.line(X=x, Y=y, opts=dict(title='Line', xlabel='x', ylabel='y'))
