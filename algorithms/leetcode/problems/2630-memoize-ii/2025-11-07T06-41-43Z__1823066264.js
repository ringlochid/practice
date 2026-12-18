/**
 * @param {Function} fn
 * @return {Function}
 */
function memoize(fn) {
    const root = new Map();
    return function(...args) {
        let curr = root;
        let prev = root;
        let i = 0;
        while (i < args.length && curr.has(args[i])){
            prev = curr;
            curr = curr.get(args[i]);
            i ++;
        }
        if (i === args.length){
            if (curr.has("TERM")){
                return curr.get("TERM");
            }
        }
        while (i < args.length){
            curr.set(args[i], new Map());
            prev = curr;
            curr = curr.get(args[i]);
            i ++;
        }
        const tmpres = fn(...args);
        curr.set("TERM", tmpres);
        return curr.get("TERM");
    }
}


/** 
 * let callCount = 0;
 * const memoizedFn = memoize(function (a, b) {
 *	 callCount += 1;
 *   return a + b;
 * })
 * memoizedFn(2, 3) // 5
 * memoizedFn(2, 3) // 5
 * console.log(callCount) // 1 
 */