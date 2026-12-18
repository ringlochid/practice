class Solution {
    public String convert(String s, int numRows) {
        if (numRows == 1 || numRows >= s.length()) {
            return s;
        }

        StringBuilder[] rows = new StringBuilder[numRows];
        for (int i = 0; i < numRows; i++) {
            rows[i] = new StringBuilder();
        }

        boolean down = false;
        int currentRow = 0;

        for (char c : s.toCharArray()) {
            rows[currentRow].append(c);

            if (currentRow == 0 || currentRow == numRows - 1) {
                down = !down;
            }
            currentRow += down ? 1 : -1;
        }

        StringBuilder out = new StringBuilder();
        for (StringBuilder sb : rows) {
            out.append(sb);
        }
        return out.toString();
    }
}
