#include <unordered_map>
#include <string>
using namespace std;
#include <algorithm>
class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int l = 0;
        int count = 0;
        unordered_map<char, int> maps;
        int n = s.size();
        if (s.empty()) {
            return 0;
        }
        for (int r = 0; r < n; r++) {
            while (maps[s[r]] == 1) {
                maps[s[l]]--;
                l++;
            }
            maps[s[r]]++;
            count = max(count, r-l+1);
        }
        return count;
    }

};
