---
title: Hỏi máy chủ của chính bạn
source: content/F5-programming-and-data-for-chemists/12-databases/06-ask-your-own-server.md
source_hash: 459cc7ac
translator: agent:vi-2026-12
reviewed_by: ""
---

Một dịch vụ thật không phải chỗ để thử lần đầu. Chương trình của bạn có lỗi thì người khác phải trả giá. Vì thế bạn thử nó trên một máy chủ của riêng mình. Máy chủ ấy không sợ hỏng, và nó ghi lại mọi việc bạn làm.

## Hai cửa sổ {#sec:dbs-lab}

**Chưa có người nào làm thử.** Chúng tôi đã chạy cả hai chương trình, và các kết quả in ra trên trang này lấy từ lần chạy ấy. Nhưng chưa có ai ngồi xuống với trang này và làm thử từng bước cho chúng tôi.

**Câu hỏi.** Danh sách của bạn có chín cái tên, viết bằng tiếng Anh vì máy chủ chỉ biết tiếng Anh: `water` (nước), `salt` (muối), `table-salt` (muối ăn), `caffeine`, `sugar` (đường), `ice` (nước đá), `aspirin`, `quartz` (thạch anh), `vinegar` (giấm). Máy chủ cố tình khó tính. Cuối cùng bao nhiêu bản ghi trong chín bản ghi sẽ tốt? Muốn có chúng, chương trình của bạn phải gửi đi bao nhiêu câu hỏi?

Hãy viết cả hai con số ra trước khi đi tiếp: ______ bản ghi, ______ câu hỏi.

::: figure fig:dbs-lab-windows {fig=f5-12-lab-practice-server width=1}
Hai cửa sổ trên một máy tính. Bên trái, máy chủ viết một dòng cho mỗi câu hỏi. Bên phải, chương trình của bạn hỏi. Dây mạng có thể rút ra.
:::

:::: lab lab:dbs-your-own-server (Máy chủ của chính bạn) {kind=data data=F1/cod-1538173-ice}

Bạn cần một máy tính có Go và thư mục `examples` của bộ sách này. Không cần chất nào cả. Cho đến bước 7, không có gì rời khỏi máy tính của bạn, và bạn có thể tắt mạng cho chắc. Nếu không có máy tính, hãy làm các bước 2, 4, 5 và 6 với nhật kí trong @fig:dbs-lab-log. Bài này mất khoảng một tiếng.

**Ở nhà.**

1. Khởi động máy chủ trong cửa sổ thứ nhất bằng `go run ./F5/cmd/12-server`. Hãy nhìn địa chỉ của nó. Địa chỉ ấy phải bắt đầu bằng `127.0.0.1`. Máy chủ chỉ dành cho máy tính này, nên đừng đổi chỗ đó.
2. Đọc trang quy định trong một trình duyệt: `http://127.0.0.1:8012/robots.txt`. Thư mục nào đóng cửa với bạn? Giữa hai câu hỏi bạn phải đợi bao lâu?
3. Viết chương trình của riêng bạn cho danh sách. Bắt đầu từ đoạn mã của @sec:dbs-two-programs rồi thêm từng thứ một: một vòng lặp qua các cái tên, ba chữ số, khoảng nghỉ, kho. Nếu không muốn viết, hãy khởi động chương trình của chúng tôi trong cửa sổ thứ hai bằng `go run ./F5/cmd/12-ask`.
4. Sang cửa sổ thứ nhất và đọc nhật kí. Mỗi dòng có thời gian tính bằng giây, ba chữ số, đường dẫn, và tên của chương trình đã hỏi. Hãy tìm ra bốn kiểu đợi, và nói vì sao mỗi lần chương trình lại đợi.
5. Nhìn các bản ghi đã về. `Check` từ chối bản ghi nào? Hãy thử lại bằng bút chì và các khối lượng của Chương 1.
6. Khởi động chương trình của bạn lần thứ hai. Đếm các dòng mới trong nhật kí. Nó hỏi lại cho những cái tên nào, và như thế có đúng không?

**Một câu hỏi gửi ra thế giới.**

7. Chỉ làm khi các bước 1 đến 6 đã suôn sẻ: đọc trang đầu của Crystallography Open Database trong trình duyệt, tìm xem trang ấy nói gì về các chương trình và về giấy phép, rồi thử địa chỉ của trang quy định. Nếu ở đó có điều gì nói không, hãy dừng tại đây. Nếu không, chạy `go run ./F5/cmd/12-ice` một lần. Nó hỏi xin một bản ghi và giữ bản ghi ấy lại.
8. Tự tay mở hai trang trong trình duyệt: nước ở PubChem, và nước ở NIST Chemistry WebBook. Việc này không dùng chương trình. Tìm nhiệt độ sôi trên mỗi trang, rồi tìm xem mỗi con số từ đâu mà ra. Ghi vào bảng.

| | PubChem | NIST Chemistry WebBook |
| ---------------- | ---------------- | ---------------- |
| Nhiệt độ sôi, kèm đơn vị | | |
| Điều kiện (áp suất) | | |
| Nguồn của con số | | |
| Ngày tháng của nguồn | | |

::::

Hai điều về những cái tên này. Chúng tôi chọn các chất hằng ngày để bạn thấy quen. Quen không có nghĩa là vô hại: caffeine và aspirin là chất độc khi dùng lượng lớn, và ngay cả muối cũng vậy. Còn một bản ghi trong cơ sở dữ liệu không phải là lí do để mua một chất, nếm nó, hay trộn nó với một chất khác.

## So sánh {#sec:dbs-lab-compare}

Hãy tự làm các bước của bạn trước đã. Đây là những gì chương trình của chúng tôi in ra.

```text
water H2O 18.015 g/mol <nil>
salt NaCl 58.44 g/mol <nil>
http://127.0.0.1:8012/record/table-salt: 301: the record moved to /record/salt; correct your list
caffeine C8H10N4O2 194.194 g/mol <nil>
... http://127.0.0.1:8012/record/sugar: too fast, we wait 1s
... http://127.0.0.1:8012/record/sugar: too fast, we wait 2s
sugar C12H22O11 324.297 g/mol sugar: the record says 324.297 g/mol, and the formula C12H22O11 gives 342.297
... http://127.0.0.1:8012/record/ice: too fast, we wait 1s
... http://127.0.0.1:8012/record/ice: too fast, we wait 2s
... http://127.0.0.1:8012/record/ice: too fast, we wait 4s
... http://127.0.0.1:8012/record/ice: too fast, we wait 8s
http://127.0.0.1:8012/record/ice: five times "too fast"; we stop here
http://127.0.0.1:8012/record/aspirin: 200: a page came, and we wanted data
http://127.0.0.1:8012/record/quartz: 500: the service has a fault of its own; try once more tomorrow
http://127.0.0.1:8012/record/vinegar: 404: no such record; is the address right?
http://127.0.0.1:8012/drafts/water: the rules of the place close this address; we do not ask
16 questions went out; the answers are in /tmp/f5-ask-lab
```

::: figure fig:dbs-lab-log {fig=f5-12-lab-log-of-the-server width=1}
Nhật kí của máy chủ tập dượt, vẽ thành đồ thị. Thời gian đi về bên phải, và mỗi địa chỉ có một hàng riêng. Bạn thấy được khoảng nghỉ một giây, câu trả lời chậm, và những khoảng đợi ngày càng dài.
:::

Còn đây là toàn bộ nhật kí của lần chạy ấy.

```text
the practice server listens at http://127.0.0.1:8012
  0.0 s  200  /robots.txt         ask-lab/1.0
  1.0 s  200  /record/water       ask-lab/1.0
  2.0 s  200  /record/salt        ask-lab/1.0
  3.0 s  301  /record/table-salt  ask-lab/1.0
  4.0 s  200  /record/caffeine    ask-lab/1.0
  8.4 s  429  /record/sugar       ask-lab/1.0
  9.4 s  429  /record/sugar       ask-lab/1.0
 11.4 s  200  /record/sugar       ask-lab/1.0
 12.4 s  429  /record/ice         ask-lab/1.0
 13.5 s  429  /record/ice         ask-lab/1.0
 15.6 s  429  /record/ice         ask-lab/1.0
 19.7 s  429  /record/ice         ask-lab/1.0
 27.9 s  429  /record/ice         ask-lab/1.0
 29.1 s  200  /record/aspirin     ask-lab/1.0
 30.2 s  500  /record/quartz      ask-lab/1.0
 31.2 s  404  /record/vinegar     ask-lab/1.0
```

- **Bản ghi tốt.** Ba cái tên trong danh sách qua được mọi cửa: water, salt và caffeine. Sáu cái còn lại thì không, và mỗi cái có một lí do riêng.
- **Câu hỏi.** Chương trình đếm được 16, và nhật kí có 16 dòng. Dòng đầu là trang quy định. Địa chỉ bị đóng `/drafts/water` không có trong nhật kí, vì chương trình chưa hề hỏi tới.
- **Bốn kiểu đợi.** Một giây sau mỗi câu trả lời, vì quy định yêu cầu thế. Ba giây cho caffeine, vì câu trả lời đến chậm. Một rồi hai giây cho sugar, và đến câu hỏi thứ ba thì được. Một, hai, bốn rồi tám giây cho ice, và sau đó chương trình bỏ cuộc. Các khoảng thời gian trong nhật kí dài hơn những con số này một chút, vì máy tính của chúng tôi còn bận việc khác.
- **Lời từ chối của `Check`.** Bản ghi của đường về với số 200, JSON viết đúng, có một con số trông ổn và có nguồn. Nhưng 324,297 không phải khối lượng của $\ce{C12H22O11}$. Hai chữ số đã đổi chỗ. Ba chữ số của câu trả lời không thể biết điều đó.
- **Lần chạy thứ hai.** Trong lần chạy thứ hai có 10 câu hỏi được gửi đi. Chương trình không hỏi lại water, salt, caffeine và sugar, vì câu trả lời của chúng đã nằm trong kho. Trang quy định thì hỏi lại, vì quy định có thể thay đổi, và địa chỉ cũ của muối cũng thế. Những dòng mới còn lại là các tên chưa có câu trả lời tốt: ice năm lần, rồi aspirin, quartz và vinegar.

Để bản ghi đường có khối lượng sai nằm lại trong kho, như thế có đúng không? Chỗ này có thể tranh luận. Kho giữ những gì dịch vụ đã nói, và dịch vụ quả thật đã nói như thế. Chương trình của chúng tôi kiểm tra lại bản ghi mỗi lần lấy ra. Nếu thích, bạn cho chương trình của mình vứt bản ghi nào không qua được kiểm tra. Khi đó ngày mai nó sẽ hỏi lại, và có thể ai đó đã sửa xong. Hãy ghi lại bạn đã chọn cách nào.

**Bạn đã tìm ra điều gì?** Máy chủ không hề cho bạn biết bạn đã gửi đến một chương trình thuộc loại nào. Bạn đọc ra điều ấy từ các thời điểm trong nhật kí. Ai trông coi một dịch vụ cũng đọc được về bạn đúng như thế.
