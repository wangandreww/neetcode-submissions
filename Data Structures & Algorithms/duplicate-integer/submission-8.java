class Solution {
    public boolean hasDuplicate(int[] nums) {
       Map<Integer,Integer> dups = new HashMap<>();

       for (int i:nums){
            if (!dups.containsKey(i)){
                dups.put(i,0);
            }
            else{
                return true;
            }
       }
       return false;
            
    }
}
