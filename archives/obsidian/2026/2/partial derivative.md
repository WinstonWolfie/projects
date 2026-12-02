## Chain rule example

$f(x,y) = \cos(xy) + \frac{x}{y}$

$f_x(x,y) = -\sin(xy) \cdot y + \frac{1}{y} = -y \sin(xy) + \frac{1}{y}$

$f_y(x,y) = -\sin(xy) \cdot x + x(-y^{-2}) = -x \sin(xy) - \frac{x}{y^2}$

Note that to apply the [[chain rule]], we first find the [[derivative]] of $\cos(u)$ where $u=xy,$ which is $-\sin(u),$ then find the partial derivative of $xy$ with respect to $x:$ $\frac{\partial}{\partial x}(xy)=y,$ then multiply the two.
