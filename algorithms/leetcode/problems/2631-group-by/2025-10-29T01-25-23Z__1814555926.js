/**
 * @param {Function} fn
 * @return {Object}
 */
Array.prototype.groupBy = function(fn) {
    const gpa = Object.create(null);
    for (i = 0; i < this.length; i ++){
        (gpa[fn(this[i])] ||= []).push(this[i]);
    }
    return gpa;
};

/**
 * [1,2,3].groupBy(String) // {"1":[1],"2":[2],"3":[3]}
 */