/**
 * @param {number[]} arr
 * @param {Function} fn
 * @return {number[]}
 */
var filter = function(arr, fn) {
    const newarr = []
    for(i = 0; i < arr.length; i++){
        if (fn(arr[i], i)){
            newarr.push(arr[i])
        }
    }
    return newarr
};