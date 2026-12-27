//Time Complexity: O(N^M) or Exponential
//Space Complexity: O(H) where H is height of tree
//Did this code successfully run on Leetcode : Yes
//Any problem you faced while coding this : No

class Solution {
    List<List<Integer>> result;
    public List<List<Integer>> combinationSum(int[] candidates, int target) {
        this.result = new ArrayList<>();
        helper(candidates, target, 0, new ArrayList<>());
        return result;
    }
    private void helper(int[] candidates, int target, int pivot, List<Integer> path){
        //base
        if(target < 0) return;

        if(target == 0){
            result.add(new ArrayList<>(path));
            return;
        }

        //logic
        for(int i = pivot; i < candidates.length; i++){
            //action
            path.add(candidates[i]);
            //recurse
            helper(candidates, target-candidates[i], i, path);
            //backtrack
            path.remove(path.size()-1);
        }
    }
}