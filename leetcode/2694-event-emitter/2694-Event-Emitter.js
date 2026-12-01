class EventEmitter {
    constructor() {
        // Maps event names to a Set of subscribed callbacks (maintains insertion order)
        this.events = new Map();
    }

    /**
     * @param {string} eventName
     * @param {Function} callback
     * @return {Object}
     */
    subscribe(eventName, callback) {
        if (!this.events.has(eventName)) {
            this.events.set(eventName, new Set());
        }

        const listeners = this.events.get(eventName);
        listeners.add(callback);

        return {
            unsubscribe: () => {
                listeners.delete(callback);
                if (listeners.size === 0) {
                    this.events.delete(eventName);
                }
                return undefined;
            }
        };
    }

    /**
     * @param {string} eventName
     * @param {Array} args
     * @return {Array}
     */
    emit(eventName, args = []) {
        if (!this.events.has(eventName)) {
            return [];
        }

        const results = [];
        for (const callback of this.events.get(eventName)) {
            results.push(callback(...args));
        }

        return results;
    }
}
