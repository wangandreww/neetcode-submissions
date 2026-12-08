class Solution {
    public int[] twoSum(int[] nums, int target) {
        
        //check the complement of the target is in nums

        //set? 

        //turn nums to set lookups become O(1) is that true? is this most optimal? 

        // but we need the index -> need to use HashMap

        Map<Integer,Integer> maps = new HashMap<>();

        for (int i = 0 ; i < nums.length; i ++){
            maps.put(nums[i], i);

        }

            
        for (int i = 0 ; i < nums.length; i ++){
            
            int complement = target - nums[i];

            if (maps.containsKey(complement) && (maps.get(complement) != i)){
                return new int[] {i,maps.get(complement)};
            }
                

        }

        return new int[] {}; 

    }
}
