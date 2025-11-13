public class Ejemplo {
    public static void main(String[] args) {
        // Operaciones básicas
        int suma = 10 + 20;
        int resta = 50 - 15;
        int multiplicacion = 4 * 8;
        int division = 100 / 5;
        int modulo = 17 % 3;
        
        // Expresiones con paréntesis
        int expr1 = (5 + 3) * 2;
        int expr2 = 10 * (3 + 7);
        int expr3 = (20 - 5) / (2 + 1);
        
        // Expresiones anidadas
        int complejo1 = ((10 + 5) * 2) - 3;
        int complejo2 = (15 / (3 + 2)) + 1;
        int complejo3 = ((8 + 2) * (5 - 1)) / 2;
        
        // Operaciones mixtas sin paréntesis
        int mixto1 = 5 + 3 * 2;
        int mixto2 = 10 - 4 / 2;
        int mixto3 = 8 * 2 + 3 - 1;
        
        // Con variables
        int a = 5;
        int b = 10;
        int c = a + b * 2;
        int d = (a + b) / 2;
        int e = a * b - c;
        
        // Expresiones con tipos diferentes
        double f1 = 10.5 + 3.2;
        double f2 = (15.0 / 2.0) + 1.5;
        float f3 = 8.0f * 2.5f;
        
        // Asignaciones compuestas (con operaciones)
        a = a + 1;
        b = b * 2;
        c = c - 5;
        
        // Expresiones largas
        int largo = (a + b) * (c - d) + e / 2;
        int largo2 = ((a * 2) + (b / 3)) - ((c + 1) * (d - 2));
        
        System.out.println(suma);
    }
}
