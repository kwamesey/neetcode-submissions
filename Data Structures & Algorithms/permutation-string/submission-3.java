
class Solution {
    public boolean checkInclusion(String s1, String s2) {
        HashMap<Character,Integer> cur = new HashMap<>();
        HashMap<Character,Integer> perm = new HashMap<>();
        int k = s1.length();
        for (int i = 0; i < s1.length(); i++){
            perm.put(s1.charAt(i), perm.getOrDefault(s1.charAt(i),0) + 1);
        if (s1.length() > s2.length()) {
            return false;
        }
        }//for
        for (int i= 0; i < k; i++){
            cur.put(s2.charAt(i), cur.getOrDefault(s2.charAt(i),0)+1);
        }
        if (cur.equals(perm)){
            return true;
        }
        for (int i =0; i < s2.length() - k; i++){
            char lead = s2.charAt(i+k);
            char trail = s2.charAt(i);

            cur.put(trail,cur.get(trail) -1);
            if (cur.get(trail) == 0){
                cur.remove(trail);
            }
            cur.put(lead,cur.getOrDefault(lead,0)+ 1);

            if (cur.equals(perm)){
                return true;
            }

        }
        
        return false;
    }
}
