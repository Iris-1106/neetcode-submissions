class Solution {
    public int subarraySum(int[] nums, int k) {
        int res=0,cursum=0;
        HashMap<Integer,Integer> prefixSums=new HashMap<>();
        prefixSums.put(0,1);
        for(int n:nums){
            cursum+=n;
            int diff=cursum-k;
            res+=prefixSums.getOrDefault(diff,0);
            prefixSums.put(cursum,prefixSums.getOrDefault(cursum,0)+1);
        }
        return res;
        
    }
}