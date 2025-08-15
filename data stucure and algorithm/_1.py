# linear search-
# def locate_card1(cards,query):
#     position=0

#     while True:
#         if cards[position]==query:
#             return position
#         else:
#             position+=1
#         if position==len(cards):
#             return -1    
# cards=[13,11,10,7,4,3,2,1]
# query=7
# output=5
# result=locate_card1(cards,query)
# print(f"{result}: {result==output}")


#binary search:-

# def locate_card(cards,query):
#     low,high=0,len(cards)-1

#     while low<=high:
#         mid=(low+high//2)
#         mid_number=cards[mid]

          

#         print(f"low:-{low }   high:{high} mid: {mid} mid_number:- {mid_number}")
#         if mid_number==query:
#             return mid
#         elif mid_number>query:
#             low=mid+1
#         else :
#             high=mid-1
#     return -1    


   
# cards=[13,11,10,7,4,3,2,1]
# query=7
# output=1
# result=locate_card(cards,query)
# print(f"{result}: {result==output}")









def test_location(cards,query,mid):
    mid_number=cards[mid]
    print(f"mid : {mid} mid_number:{mid_number}")
    if mid_number==query:
        if mid-1>=0 and cards[mid-1]==query:
            return "left"
        else:
            return "found"
    elif mid_number<query:
        return "left"
    else:
        return "right"

def locate_cards(cards,query):
    low,high=0,len(cards)-1

    while low<=high:
        print(f"low : {low} high:{high}")
        mid=(low+high)//2
        result=test_location(cards,query,mid)

        if result=="found":
            return mid
        elif result=="left":
             high = mid-1
        elif result=="right":
             low = mid+1            
cards=[13,7,7,7,4,3,2,1]
query=7
output=1
result=locate_cards(cards,query)
print(f"{result}: {result==output}")
