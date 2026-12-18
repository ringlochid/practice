var TimeLimitedCache = function() {
    this.cache = new Map();
};

/** 
 * @param {number} key
 * @param {number} value
 * @param {number} duration time until expiration in ms
 * @return {boolean} if un-expired key already existed
 */
TimeLimitedCache.prototype.set = function(key, value, duration) {
    let updated = false;
    if (this.cache.has(key)){
        updated = true;
        const prev = this.cache.get(key);
        const ptid = prev.tid;
        if (prev && prev.tid){
            clearTimeout(ptid);
        }
    }
    const tid = setTimeout(() => {this.cache.delete(key);}, duration);
    this.cache.set(key, {value, tid})
    return updated
};

/** 
 * @param {number} key
 * @return {number} value associated with key
 */
TimeLimitedCache.prototype.get = function(key) {
    if (!this.cache.has(key)) return -1;
    return this.cache.get(key).value;
};

/** 
 * @return {number} count of non-expired keys
 */
TimeLimitedCache.prototype.count = function() {
    return this.cache.size
};

/**
 * const timeLimitedCache = new TimeLimitedCache()
 * timeLimitedCache.set(1, 42, 1000); // false
 * timeLimitedCache.get(1) // 42
 * timeLimitedCache.count() // 1
 */