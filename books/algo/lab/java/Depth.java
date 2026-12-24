/** How deep can a simple recursion go before the call stack overflows? */
public class Depth {
    static int depth = 0;
    static void down() { depth++; down(); }
    static long sumRec(int n) { return n == 0 ? 0 : n + sumRec(n - 1); }
    static long sumLoop(int n) { long s = 0; for (int i = 1; i <= n; i++) s += i; return s; }
    public static void main(String[] args) {
        try { down(); } catch (StackOverflowError e) { System.out.printf("Java 21, default stack: StackOverflowError at depth %,d%n", depth); }
        try { sumRec(1_000_000); } catch (StackOverflowError e) { System.out.println("   sumRec(1,000,000): StackOverflowError"); }
        System.out.printf("   sumLoop(1,000,000) = %,d%n", sumLoop(1_000_000));
    }
}
