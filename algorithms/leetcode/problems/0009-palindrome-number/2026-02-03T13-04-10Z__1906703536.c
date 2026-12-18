bool isPalindrome(int x) {
    if (x < 0){ return false; }
    if (x == 0) {return true;}
    long reversed = 0;
    int curr = x;
    while (curr != 0){
        int rem = curr % 10;
        curr /= 10;
        reversed = 10 * reversed + rem;
    }
    return x == reversed;
}