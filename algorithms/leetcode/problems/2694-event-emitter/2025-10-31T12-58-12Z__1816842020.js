class EventEmitter {
    
    sub_list = {}
    
    /**
     * @param {string} eventName
     * @param {Function} callback
     * @return {Object}
     */
    subscribe(eventName, callback) {
        if (!this.sub_list.hasOwnProperty(eventName)){
            this.sub_list[eventName] = [];
        }
        const id = this.sub_list[eventName].length;
        this.sub_list[eventName].push(callback);
        return {
            unsubscribe: () => {
                this.sub_list[eventName][id] = false;
                return;
            }
        };
    }
    
    /**
     * @param {string} eventName
     * @param {Array} args
     * @return {Array}
     */
    emit(eventName, args = []) {
        const res = [];
        if (!this.sub_list[eventName] || this.sub_list[eventName].length === 0) return [];
        for (let i = 0; i < this.sub_list[eventName].length; i++){
            const fn = this.sub_list[eventName][i];
            if (typeof fn === "function") {
                res.push(fn(...args));
            }
        }
        return res;
    }
}

/**
 * const emitter = new EventEmitter();
 *
 * // Subscribe to the onClick event with onClickCallback
 * function onClickCallback() { return 99 }
 * const sub = emitter.subscribe('onClick', onClickCallback);
 *
 * emitter.emit('onClick'); // [99]
 * sub.unsubscribe(); // undefined
 * emitter.emit('onClick'); // []
 */