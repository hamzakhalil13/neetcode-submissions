class Solution {
    public boolean hasDuplicate(int[] nums) {
        HashSet<Integer> s = new HashSet<Integer>();

        for(Integer n : nums){
            if(s.contains(n)){
                return true;
            }
            else{
                s.add(n);

            }
        }
        return false;
    }
}