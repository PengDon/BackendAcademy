/**
 * Java面向对象编程示例
 * 演示：继承、多态、封装、抽象类与接口
 */

// 定义接口
interface Shape {
    double calculateArea();
    double calculatePerimeter();
}

// 定义抽象类
abstract class AbstractShape implements Shape {
    protected String color;
    
    // 构造方法
    public AbstractShape(String color) {
        this.color = color;
    }
    
    // 封装：getter和setter
    public String getColor() {
        return color;
    }
    
    public void setColor(String color) {
        this.color = color;
    }
    
    // 抽象方法已在接口中定义
}

// 具体实现类 - 继承
class Circle extends AbstractShape {
    private double radius;
    
    public Circle(String color, double radius) {
        super(color);
        this.radius = radius;
    }
    
    @Override
    public double calculateArea() {
        return Math.PI * radius * radius;
    }
    
    @Override
    public double calculatePerimeter() {
        return 2 * Math.PI * radius;
    }
}

// 具体实现类 - 继承
class Rectangle extends AbstractShape {
    private double width;
    private double height;
    
    public Rectangle(String color, double width, double height) {
        super(color);
        this.width = width;
        this.height = height;
    }
    
    @Override
    public double calculateArea() {
        return width * height;
    }
    
    @Override
    public double calculatePerimeter() {
        return 2 * (width + height);
    }
}

// 主类 - 演示多态
public class OOPExample {
    public static void main(String[] args) {
        // 多态：使用接口引用指向具体实现
        Shape circle = new Circle("红色", 5.0);
        Shape rectangle = new Rectangle("蓝色", 4.0, 6.0);
        
        // 调用多态方法
        System.out.println("圆形信息：");
        System.out.println("颜色: " + ((AbstractShape)circle).getColor());
        System.out.println("面积: " + circle.calculateArea());
        System.out.println("周长: " + circle.calculatePerimeter());
        
        System.out.println("\n矩形信息：");
        System.out.println("颜色: " + ((AbstractShape)rectangle).getColor());
        System.out.println("面积: " + rectangle.calculateArea());
        System.out.println("周长: " + rectangle.calculatePerimeter());
    }
}