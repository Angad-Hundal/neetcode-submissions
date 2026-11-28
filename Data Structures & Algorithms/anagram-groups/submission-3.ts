class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */


    createMapping(strs: string[]): Map<string, string[]>{

        let mapping = new Map<string, string[]>()

        for (const s of strs){
            let key = s.split("").sort().join("");
            let value = mapping.get(key) ?? []
            value.push(s)
            mapping.set(key, value)
        }

        return mapping

    }


    groupAnagrams(strs: string[]): string[][] {
        /**
         * sort every entry and create a mapping with that key
         * for all the entries; append to that mapping
         * return a list of values 
         */

        let mapping = this.createMapping(strs)

        // now we have the mapping
        let result = []

        for (const values of mapping.values()){
            result.push(values)
        }

        return result

        
    }
}
