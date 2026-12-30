class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        st=[]
        for i in asteroids:
            if i>0 or len(st)==0 or st[-1]<0:
                st.append(i)
            else:
                x=abs(i)
                while len(st)!=0 and st[-1]>0:
                    if st[-1]<x:
                        st.pop()
                    elif st[-1]>x:
                        break
                    else:
                        st.pop()
                        break
                else:
                    st.append(i)
        return st