class Solution {
    public String convert(String s, int numRows) {
        if(numRows == 1){
            return s;
        }
        String[] rows = new String[numRows];
        for (int i = 0; i < numRows; i++) {
            rows[i] = "";
        }
        boolean down = false;
        int currentrow = 0;
        for (char c : s.toCharArray()){
            rows[currentrow] += c;
            if(currentrow % (numRows-1) == 0){
                down = !down;
            }
            currentrow += down? 1:-1;
        }
        String out = "";
        for (String str : rows){
            out += str;
        }
        return out;
    }
}