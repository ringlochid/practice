/**
 * @param {Array<Function>} functions
 * @return {Promise<any>}
 */
var promiseAll = function (functions) {
    const func_len = functions.length;
    const res = new Array(func_len).fill(null);
    let curr = 0;

    return new Promise((resolve, reject) => {
        if (func_len === 0){
            resolve([])
        }
        functions.forEach((func, idx) => {
            func()
            .then((val) => {
                res[idx] = val;
                curr ++;
                if (curr === func_len){
                    resolve(res);
                }
            })
            .catch((err) => reject(err));
        });
    });
};

/**
 * const promise = promiseAll([() => new Promise(res => res(42))])
 * promise.then(console.log); // [42]
 */