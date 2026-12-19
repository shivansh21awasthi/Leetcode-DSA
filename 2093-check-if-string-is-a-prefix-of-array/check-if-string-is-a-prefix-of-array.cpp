class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        string pre = "";
        for (const string& w : words) {
            pre += w;
            cout << pre << endl;
            if (pre == s) {
                return true;
            }
        }
        return false;
    }
};