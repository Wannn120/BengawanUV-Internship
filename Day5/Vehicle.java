public class main {
    private String brand;
    private String model;

    public main(String brand, String model) {
        this.brand = brand;
        this.model = model;
    }

    public String getBrand() {
        return brand;
    }

    public void setBrand(String brand) {
        this.brand = brand;
    }

    public String getModel() {
        return model;
    }

    public void setModel(String model) {
        this.model = model;
    }

    @Override
    public String toString() {
        return brand + " " + model;
    }

    public static void main(String[] args) {
        main vehicle = new main(args[0], args[1]);
        System.out.println(vehicle);
    }
}
