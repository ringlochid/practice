/**
 * @param {Function} fn
 * @param {number} t
 * @return {Function}
 */
var throttle = function(fn, t) {
    let id = false;
    let nxt = 0;
    return function(...args) {
        if (id === false){
            fn(...args);
            nxt = Date.now() + t;
            id = 1;
        }
        else{
            if (nxt <= Date.now()){
                fn(...args);
                nxt = Date.now() + t;
                return
            }
            clearTimeout(id);
            id = setTimeout(() => {
                fn(...args);
                nxt = Date.now() + t;
            }, nxt - Date.now());
        }
    }
};

/**
 * const throttled = throttle(console.log, 100);
 * throttled("log"); // logged immediately.
 * throttled("log"); // logged at t=100ms.
 */