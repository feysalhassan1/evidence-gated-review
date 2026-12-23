# 5 Ranking of applications

5.1 `rank_applications(applications)` returns a list of application ids in assessment order. `applications` is a list. Each item is a dict with the keys "id" (a non-empty string), "points" (an int), "date" (a `datetime.date`) and "reference" (a string). A value that is not a list, an item that is not a dict, a missing key, a value of the wrong type, an empty id or a repeated id raises `ValueError`. An empty list returns an empty list.

5.2 Applications are ordered by points, higher points first.

5.3 Where two applications have equal points, the application with the earlier date comes first.

5.4 Where two applications have equal points and equal dates, the application whose reference sorts first as a string comes first. Strings are compared character by character; where one is a prefix of the other, the shorter string sorts first.

5.5 Where two applications also have equal references, the application whose id sorts first as a string comes first, by the same comparison.

5.6 The result contains each id once and has the same length as `applications`.
