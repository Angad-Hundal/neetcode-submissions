class LRUCache {
    /**
     * @param {number} capacity
     */

    capacity: number;
    store: Map<number, number>;

    constructor(capacity: number) {
        this.capacity = capacity;
        this.store = new Map<number, number>();
    }

    /**
     * @param {number} key
     * @return {number}
     */
    get(key: number): number {
        /**
         * if key not in store
         * return -1
         * if key in store
         * delete it and then add it back
         * return the value of that key
         */

        if (!this.store.has(key)){
            return -1
        }
        let value = this.store.get(key)

        this.store.delete(key)
        this.store.set(key, value)
        return value
    }

    /**
     * @param {number} key
     * @param {number} value
     * @return {void}
     */
    put(key: number, value: number): void {

        if (this.store.has(key)){
            this.store.delete(key)
        }

        this.store.set(key, value)

        if (this.store.size > this.capacity){
            const firstKey = this.store.keys().next().value;
            this.store.delete(firstKey)
        }
    }
}
