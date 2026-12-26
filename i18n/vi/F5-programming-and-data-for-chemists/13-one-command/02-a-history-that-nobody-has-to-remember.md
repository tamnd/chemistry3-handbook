---
title: Một lịch sử không ai phải nhớ
source: content/F5-programming-and-data-for-chemists/13-one-command/02-a-history-that-nobody-has-to-remember.md
source_hash: db82d90f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hôm thứ ba, chương trình của bạn in ra số vòng xúc tác 918 mỗi giây cho enzyme. Hôm thứ sáu nó in 838. Từ đó đến nay bạn không động đến phép khớp. Bạn gần như chắc chắn. Bạn đã đổi màu các điểm, đã viết một trang, và sáng thứ tư có một chuyện gì đó, trước buổi xê-mi-na. Chuyện gì nhỉ?

## Các bước trên một sợi dây {#sec:onc-beads}

Trí nhớ của bạn không sinh ra để làm việc này. Nó giữ lại buổi xê-mi-na và đánh rơi dòng mã mà bạn đã sửa lúc mười giờ kém mười. Vậy hãy để máy nhớ. Ý tưởng này đã cũ, và bạn làm được cả với giấy: mỗi khi xong một phần việc, hãy bỏ một bản sao của cả thư mục vào phong bì, ghi ngày và một câu lên đó, rồi đặt lên chồng. Đừng bao giờ mở các phong bì cũ ra để sửa. Hãy làm tiếp trong thư mục.

::: figure fig:onc-beads {fig=f5-13-history-as-beads width=1}
Một lịch sử: mỗi hạt là cả thư mục ở một thời điểm, có ngày và có một câu. Lịch sử này do chúng tôi bịa ra, và mười bước của nó là mười bước trong mục này.
:::

Một chương trình làm được việc ấy mà không cần giấy, và nó làm thêm hai việc. Nó so sánh hai phong bì rồi chỉ cho bạn những dòng khác nhau. Và nó mang bất kì phong bì cũ nào trở lại trong một giây.

Việc này gọi là **quản lí phiên bản**. Một *phiên bản* là trạng thái của thư mục ở một bước. Chương trình được dùng nhiều nhất cho việc này tên là *Git*. Linus Torvalds bắt đầu viết nó vào tháng 4 năm 2005, vì những người cùng nhau viết Linux cần một chương trình như thế, và chỉ sau vài ngày nó đã giữ lịch sử của chính mình [@wikipediagit2026]. Nó chạy trong bất kì thư mục nào trên đĩa của bạn, không cần mạng, và không mất tiền.

Bạn chỉ cần biết vài từ của nó. Gõ chúng trong thư mục của dự án.

| Bạn gõ gì | Nó làm gì |
| ---------------------------- | -------------------------------------------------- |
| `git init` | mở đầu một lịch sử trong thư mục này |
| `git add .` | lấy mọi tệp đã thay đổi cho bước tiếp theo |
| `git commit -m "one sentence"` | ghi lại một bước, với ngày và câu của bạn |
| `git log --oneline` | cho xem mọi bước, bước mới nhất ở trên cùng |
| `git diff` | cho xem những dòng bạn đã sửa kể từ bước trước |
| `git show cc08dc3` | cho xem một bước cũ đã sửa những gì |

Từ lạ lùng ở hàng cuối là tên của một bước. Nó từ đâu ra là chuyện của @sec:onc-one-character. Đây là lịch sử trong @fig:onc-beads, đúng như Git in ra.

```text
$ git log --oneline
c2f61fa a better word in the first page
d247c71 grey dots in place of red ones
52144cb first page: what each folder holds
cc08dc3 leave out the first reading of each run
375be3d the numbers of the paper beside ours
209d3c9 the seed stands on the command line
e7702eb draw whole runs again, 300 times
2132ad6 larger dots in the plots
812765e words and units on both axes
35bbe10 fit the law of the whole run to all 18 runs
```

Những câu này viết bằng tiếng Anh, vì trong cuốn sách này các chương trình dùng tiếng Anh. Từ dưới lên, chúng nói: khớp định luật cho trọn lần đo với cả 18 lần đo; ghi chữ và đơn vị lên hai trục; vẽ điểm to hơn; rút lại trọn từng lần đo, 300 lượt; đưa hạt giống ra dòng lệnh; đặt các số của bài báo cạnh số của ta; bỏ số đo đầu tiên của mỗi lần đo; trang đầu: mỗi thư mục giữ gì; điểm màu xám thay cho màu đỏ; một chữ hay hơn trong trang đầu.

Hãy đọc từ dưới lên. Bạn có theo được công việc không? Bạn không có mặt ở đó, vậy mà bạn biết gần hết những gì đã xảy ra trong bốn ngày ấy.

## Mỗi bước một câu {#sec:onc-sentence}

Bạn theo được là nhờ những câu ấy. Cùng lịch sử này cũng có thể ghi `changes`, `changes`, `fix`, `new`, `fix 2`, `Wednesday`: thay đổi, thay đổi, sửa, mới, sửa 2, thứ tư. Mọi bước vẫn còn đó, mà không ai tìm ra được gì.

::: figure fig:onc-sentence {fig=f5-13-good-sentence-bad-sentence width=1}
Ba bước, mỗi bước có một câu chẳng giúp được ai và một câu có ích.
:::

Điều gì làm cho cột bên phải của @fig:onc-sentence hay hơn? Câu nào cũng nói cái gì đã thay đổi trong *công việc*, không phải trong tệp. Có một dòng đã được sửa thì máy tự biết. Vì sao nó được sửa thì chỉ mình bạn biết, và chỉ hôm nay thôi. Vậy hãy hoàn thành câu này trong đầu: "Sau bước này, thư mục sẽ ...". Và nếu bạn phải dùng đến chữ "và", có lẽ bạn đang có hai bước.

Một bước nên lớn bao nhiêu? Bằng một ý nghĩ. Nhãn trên trục là một bước. Hằng số khác cho phẩm màu là một bước khác, dù mỗi việc chỉ mất một phút. Lí do nằm ở mục sau, khi bạn phải tìm ra bước hỏng.

## Tìm ra ngày ấy {#sec:onc-find-the-day}

Trở lại với số 838. Có mười bước, và bạn biết rằng bước 1 in ra 918. Bạn cũng biết rằng bước 10 in ra 838. Ở đâu đó giữa chừng, một bước đã làm con số thay đổi. Tìm nó bằng cách nào?

Bạn có thể đi qua tất cả từ dưới lên. Như thế có khi phải xem đến chín lần, và mỗi lần xem nghĩa là bạn mang một thư mục cũ trở lại rồi chạy chương trình. Với một nghìn bước thì chẳng ai làm. Bây giờ hãy nghĩ xem bạn tìm một từ trong cuốn từ điển giấy như thế nào. Bạn mở nó ra ở khoảng giữa.

::: example ex:onc-find-the-day (Mười bước, bốn lần xem)
Hãy xem bước 5, ở giữa. Nó in 918. Vậy các bước 1 đến 5 đều tốt, và bước hỏng nằm trong năm bước cuối. Bạn mới xem một lần mà nửa chồng đã được loại.

Giữa 6 và 10 là 8. Nó in 838. Vậy bước hỏng đầu tiên là 6, 7 hoặc 8. Xem bước 7: lại 838. Chỉ còn bước 6 phải xem. Nó in 918. Vậy con số đã thay đổi ở bước 7.

Một chương trình làm đúng như thế in ra:

```text
$ go run ./F5/cmd/13-day
step 5: k_cat = 918
step 8: k_cat = 838
step 7: k_cat = 838
step 6: k_cat = 918
the number changed in step 7 and it took 4 looks
10 steps: 4 looks
100 steps: 7 looks
1000 steps: 10 looks
1000000 steps: 20 looks
```
:::

::: figure fig:onc-find-the-day {fig=f5-13-find-the-day width=1 interactive=find-the-day}
Chia đôi một lịch sử mười bước. Các bước màu xám đã bị loại. Trên trang web, bạn chọn chỗ để xem và chọn bước nào là bước hỏng.
:::

Hãy lần theo @fig:onc-find-the-day bằng một ngón tay, rồi đọc hàm làm việc ấy.

```go file=examples/F5/rebuild/day.go region=day
// FirstBad looks for the first bad one of n steps by halving, if all later ones are bad.
// It gives this step, and the steps at which it looked.
func FirstBad(n int, good func(step int) bool) (int, []int) {
    first, last := 1, n
    looks := []int{}
    for first < last {
        middle := (first + last) / 2
        looks = append(looks, middle)
        if good(middle) {
            first = middle + 1
        } else {
            last = middle
        }
    }
    return first, looks
}
```

`first` và `last` là hai đầu của phần còn đang bị nghi ngờ. Lúc đầu chúng là 1 và 10. Ở giữa (`middle`) là 5, vì phép chia các số nguyên bỏ đi phần nửa. Bước 5 tốt, nên `first` thành 6. Bước 8 hỏng. Nó có thể chính là bước hỏng đầu tiên, nên `last` thành 8 chứ không phải 7. Khi hai đầu gặp nhau thì còn lại một bước. Trọn chương trình nằm trong thư mục `examples/F5/rebuild` của kho mã đi cùng sách, và các lệnh của chương này được gõ trong thư mục `examples`.

Bạn đã biết cách chia đôi này từ phép tính pH (@sec:eqc-one-answer). Ở đó nó tìm chỗ một đường cong đi qua số 0. Ở đây nó tìm một ngày.

Có một điều bạn phải nói được ở mỗi lần xem: tốt hay hỏng. Trong trường hợp của chúng ta, đó là một phép so sánh, `near.Near(k, 918, 0.01)`, hàm lấy từ @sec:tst-near. Chính một bài kiểm thử làm cho lịch sử trở nên có ích. Và cách chia đôi tin rằng chỉ có *một* lần chuyển từ tốt sang hỏng. Nếu con số đã đúng, rồi sai, rồi lại đúng, lại sai, nó sẽ tìm ra một trong những lần chuyển ấy mà không nói cho bạn biết là còn nữa.

Vậy là bước 7, thứ tư, 9 giờ 50: "leave out the first reading of each run", bỏ số đo đầu tiên của mỗi lần đo. Ý ấy có tệ không? Không. Số đo đầu tiên đến vài giây sau lúc trộn, và nó có thể kém. Nhưng hãy nhìn xem bước này đã làm gì. Nó bỏ số đo ấy đi mà để đồng hồ chạy tiếp. Thế là mỗi lần đo bắt đầu ở giây thứ 3 với một lượng phẩm màu mà định luật coi là lượng lúc đầu, ở thời điểm 0. Mọi lần đo trông đều chậm hơn thực tế.

::: figure fig:onc-what-changed {fig=f5-13-what-changed width=1}
Chỗ sửa, như `git diff` cho thấy. Dòng có dấu trừ đã bị lấy ra, dòng có dấu cộng đã được đưa vào. Các dòng khác đứng đó để bạn tìm được chỗ.
:::

Chỗ sửa trong @fig:onc-what-changed vặn lùi đồng hồ lại, và nó là bước 11. Bây giờ chương trình in ra 911. Không phải 918 ư? Không: bỏ đi số đo đầu tiên là một lựa chọn, và nó dời hằng số đi 7 mỗi giây. Độ không đảm bảo từ các túi là 39. Vậy lựa chọn này được phép, nhưng phải nói ra, và bây giờ nó đã được nói ra, có ngày, có một câu.

## Hai người, một dòng {#sec:onc-two-people}

Bây giờ có hai người. An giúp bạn. Mỗi người có một bản sao của thư mục cùng lịch sử của nó, và cả hai cùng làm. Buổi tối, hai lịch sử được nhập lại làm một. Nếu An viết ở trang đầu còn bạn sửa một đồ thị thì chẳng có gì phải quyết định, và chương trình đặt cả hai thay đổi vào một thư mục. Nhưng nếu cả hai đã sửa đúng một dòng thì sao?

::: figure fig:onc-two-people {fig=f5-13-two-people-one-line width=1}
Hai thay đổi ở cùng một dòng. Chương trình không chọn. Nó ghi cả hai vào tệp rồi hỏi. Hai người và các con số của họ do chúng tôi bịa ra.
:::

Sau đó, trong tệp có những dòng này:

```text
<<<<<<< HEAD
dye := (end - absorbance) / 0.015 // per µmol/L
=======
dye := (end - absorbance) / 0.0159
>>>>>>> an
```

Dòng trên là của bạn: bạn đã viết đơn vị bên cạnh hằng số. Dòng dưới là của An: cô ấy bảo một cuốn sách khác ghi 0,0159. Trong một thư mục dùng chung không có lịch sử, ai lưu sau thì người ấy thắng, và người kia không bao giờ hay biết. Ở đây chương trình dừng lại và nói *conflict*, nghĩa là xung đột. Đó là một từ xấu xí cho một điều tốt. Hai người phải nói chuyện với nhau về một hằng số.

Và chuyện này đáng để nói. Với 0,0159 thì số vòng xúc tác ra 866 mỗi giây chứ không phải 918, vì khi ấy cùng một thay đổi của độ hấp thụ ứng với ít phẩm màu hơn. Số nào đúng cho ánh sáng này và dung dịch này? Các tác giả của những lần đo nói 0,015. An hỏi xem cuốn sách kia lấy con số từ đâu. Rồi một trong hai người sửa dòng ấy, giữ lại đơn vị, và ghi một bước với một câu nói rõ *vì sao*.

## Thứ gì không được nằm trong đó {#sec:onc-never}

Lịch sử không quên điều gì. Nó sinh ra để làm thế, và đôi khi đó là phiền phức. Nếu bạn đưa một mật khẩu vào ở bước 12 rồi lấy ra ở bước 13, thì nó đã biến khỏi thư mục, nhưng vẫn còn trong bước 12. Ai nhận được lịch sử thì nhận được cả mật khẩu.

::: figure fig:onc-never {fig=f5-13-never-in-the-history width=1}
Ba thứ không bao giờ được đưa vào lịch sử, và chỗ của chúng.
:::

- *Bí mật.* Mật khẩu ở lại bên ngoài thư mục. Nếu một mật khẩu đã lọt vào thì giấu nó đi cũng vô ích. Hãy đặt mật khẩu mới.
- *Con người.* Tên bệnh nhân, địa chỉ, bất cứ điều gì một người đã kể cho bạn chứ không kể cho cả thế giới. Những dữ liệu như thế có quy định riêng và có chỗ khoá riêng, và thay tên bằng một con số thường chưa đủ để giấu đó là ai.
- *Các tệp thô cỡ lớn.* Kho dữ liệu của enzyme này nặng 136 megabyte. Lịch sử giữ mọi phiên bản của mọi tệp, nên nó sẽ phình ra. Hãy gửi dữ liệu thô vào một kho lưu trữ, rồi ghi địa chỉ và tổng kiểm tra vào lịch sử. Tổng kiểm tra giúp được gì ở đây, mục sau sẽ nói.

Còn các tệp do chương trình làm ra? Chúng cũng có thể ở ngoài, theo @law:onc-made-files. Một tệp văn bản nhỏ trong thư mục, `.gitignore`, ghi tên những gì lịch sử không nên nhìn thấy. Tệp của chúng tôi có một dòng cho các kết quả: `/made/`.

::: figure fig:onc-check-history {fig=f5-13-check-history width=1}
Dùng cho phần tự kiểm tra: lịch sử mười hai bước của việc khớp một đường cong nóng chảy. Các vòng tròn cho thấy người ta đã xem ở những bước nào. Lịch sử này do chúng tôi bịa ra.
:::

::: check chk:a-history-that-nobody-has-to-remember
1. Hãy nhìn @fig:onc-check-history. Con số có thể đã thay đổi ở những bước nào? Tiếp theo bạn xem bước nào?
2. Hãy viết một câu hay cho bước này: trong chương trình đọc cái cân, có người đã thay dấu phẩy bằng dấu chấm trước khi các con số được đọc.
3. Một tệp có mật khẩu được thêm vào ở bước 4 và bị xoá ở bước 6. Đến bước 20, bạn đưa thư mục cho một người bạn, kèm cả lịch sử. Trước đó bạn phải làm gì?
4. Bạn và một người bạn đã sửa cùng một dòng, và cả hai chỗ sửa đều đúng. Chương trình làm gì, và các bạn làm gì?
:::

Bây giờ bạn trở về được bất kì ngày nào. Nhưng trước mỗi bước có một từ lạ, `cc08dc3`. Đó là một con số cho cả một thư mục, và chương trình đã tính nó ra. Làm sao một thư mục lại có số được?
