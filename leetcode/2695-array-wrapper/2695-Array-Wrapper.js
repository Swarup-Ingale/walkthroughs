class ArrayWrapper {
    /**
     * @param {number[]} nums
     */
    constructor(nums) {
        this.nums = nums;
    }

    /**
     * @return {number}
     */
    valueOf() {
        return this.nums.reduce((sum, num) => sum + num, 0);
    }

    /**
     * @return {string}
     */
    toString() {
        return `[${this.nums.join(',')}]`;
    }
}
