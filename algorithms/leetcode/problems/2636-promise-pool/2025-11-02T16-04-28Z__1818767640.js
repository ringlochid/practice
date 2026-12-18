/**
 * @param {Function[]} functions
 * @param {number} n
 * @return {Promise<any>}
 */
var promisePool = async function(functions, n) {
    return new Promise((resolve) => {
        let inuse = 0;
        let curr = 0;
        function tryadd(){
            if (curr === functions.length){
                if (inuse == 0){resolve()}
                return;
            }

            while (inuse < n && curr < functions.length){
                inuse ++;
                const fn = functions[curr]();
                curr ++;
                fn.then(() => {
                    inuse --;
                    tryadd()
                })
            }
        }
        tryadd()
    })
};

/**
 * const sleep = (t) => new Promise(res => setTimeout(res, t));
 * promisePool([() => sleep(500), () => sleep(400)], 1)
 *   .then(console.log) // After 900ms
 */