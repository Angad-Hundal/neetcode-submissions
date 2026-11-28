class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */


    /**
     * anagrams have the same character
     * we will craete a mapping
     * and then compare that mapping
     */

    createMapping(s: string): Map<string, number> {
        let map = new Map<string, number>();

        for (const char of s){
            map.set(char, (map.get(char) ?? 0) + 1)
        }
        return map;
    }

    isAnagram(s: string, t: string): boolean {

        let map1 = this.createMapping(s)
        let map2 = this.createMapping(t)


        if (map1.size != map2.size){
            return false;
        } else{

            for (const [key, value] of map1){
                if (map2.get(key) != value){
                    return false
                }
            }
        }
        return true


    }
}
