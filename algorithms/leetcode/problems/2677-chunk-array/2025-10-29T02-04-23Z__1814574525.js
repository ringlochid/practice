/**
 * @param {Array} arr
 * @param {number} size
 * @return {Array}
 */
var chunk = function(arr, size) {
    let ch = [];
    const res = []
    for (i = 0; i < arr.length; i++){
        ch.push(arr[i]);
        if (ch.length == size){
            res.push(ch);
            ch = [];
        }
    }
    if (!(ch.length == 0)){
        res.push(ch);
    }
    return res;
};
