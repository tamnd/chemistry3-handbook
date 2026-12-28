---
title: Ánh sáng theo độ cao
source: content/P9-photochemistry/12-air-in-the-sun/06-light-against-height.md
source_hash: 3ceabeae
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử bài này.** Chúng tôi lập kế hoạch trên giấy và làm các phép tính bằng một chương trình. Chưa lớp nào làm.

::: lab lab:chp-light-against-height (Ánh sáng theo độ cao) {kind=data data=E2/ozone-light materials=none}

*Câu hỏi.* Tên lửa và bóng thám không đã đếm ozone trong không khí, từng tầng một. Từ bảng của chúng, bạn có nói được ánh sáng 280 nm dừng ở đâu và ánh sáng 300 nm dừng ở đâu không?

*Trước khi bắt đầu.* Phần lớn ozone nằm giữa 15 và 30 km. Hãy viết ra hai độ cao: tôi đoán cho 280 nm là ______ km, và cho 300 nm là ______ km.

*Bảng.* Bảng có lượng ozone của một ngày trung bình [@noaa1976], cộng lại theo từng lớp 5 km. Ba cái bóng nằm ở dòng bên dưới [@wmo1985].

| Lớp tính bằng km | Số phân tử ozone trong lớp, cho mỗi cm² | Tất cả ở trên mép dưới của lớp | $\sigma N$ cho 280 nm | $\sigma N$ cho 300 nm |
| :--- | ---: | ---: | ---: | ---: |
| trên 45 | $0{,}09\times 10^{18}$ | $0{,}09\times 10^{18}$ | 0,36 | 0,04 |
| 40 đến 45 | $0{,}19\times 10^{18}$ | $0{,}28\times 10^{18}$ | | |
| 35 đến 40 | $0{,}49\times 10^{18}$ | | | |
| 30 đến 35 | $0{,}97\times 10^{18}$ | | | |
| 25 đến 30 | $1{,}72\times 10^{18}$ | | | |
| 20 đến 25 | $2{,}34\times 10^{18}$ | | | |
| 15 đến 20 | $1{,}86\times 10^{18}$ | | | |
| 10 đến 15 | $1{,}00\times 10^{18}$ | | | |
| 5 đến 10 | $0{,}36\times 10^{18}$ | | | |
| 0 đến 5 | $0{,}32\times 10^{18}$ | | | |

: Một phân tử ozone có cái bóng $3{,}92\times 10^{-18}$ cm² cho 280 nm, $3{,}80\times 10^{-19}$ cho 300 nm và $2{,}49\times 10^{-20}$ cho 320 nm.

*Các bước.*

1. Điền cột thứ ba từ trên xuống: cộng mỗi lớp vào tất cả những gì nằm trên nó.
2. Nhân với cái bóng cho 280 nm. Làm tiếp cho đến khi con số lớn hơn 10, rồi dừng.
3. Nhân với cái bóng cho 300 nm, xuống đến tận mặt đất.
4. Đánh dấu trong cả hai cột chỗ con số vượt qua 1. Đó là tầng dừng. Giữa hai mép, hãy ước lượng độ cao bằng một vạch thẳng.
5. Lấy một tờ giấy kẻ ô. Độ cao đi lên, và phần $\mathrm{e}^{-\sigma N}$ đi về bên phải, từ 0 đến 1. Vẽ hai đồ thị.

*Các câu hỏi.*

- *(a)* Hai tầng dừng ở đâu? Các dự đoán của bạn lệch bao xa?
- *(b)* Phần lớn ánh sáng 300 nm bị nhận trong lớp nào? Đó có phải là lớp có nhiều ozone nhất không?
- *(c)* Ở mặt đất còn lại phần nào của 300 nm? Và của 320 nm?
- *(d)* Vào một ngày khác, các lớp từ 10 đến 20 km có ít phân tử ozone hơn 30 phần trăm, và ở phía trên không có gì thay đổi. Tầng dừng của 300 nm có dời đi không? Ánh sáng ở mặt đất có thay đổi không?

*Những gì chúng tôi tìm được bằng một chương trình.* *(a)* Con số vượt qua 1 ở 41 km cho 280 nm và ở 27 km cho 300 nm. *(b)* Từ mép này đến mép kế tiếp, phần của 300 nm giảm từ 0,75 xuống 0,52 giữa 35 và 30 km, và từ 0,52 xuống 0,27 giữa 30 và 25 km. Vậy lớp từ 25 đến 30 km nhận nhiều nhất, 25 trong 100 photon. Lớp từ 20 đến 25 km có nhiều ozone hơn mà chỉ nhận 16, vì ít photon đến được đó hơn. *(c)* Ở mặt đất còn lại 2,9 phần trăm của 300 nm và 79 phần trăm của 320 nm. *(d)* Tầng dừng ở yên, vì nó nằm trên chỗ thay đổi. Ánh sáng ở mặt đất thì có thay đổi: bớt đi $0{,}86\times 10^{18}$ phân tử, và $\mathrm{e}^{0{,}33} = 1{,}39$. Vậy ở mặt đất có thêm 39 phần trăm photon 300 nm.

*Thay đổi một điều.* Hãy lấy một cái bóng của riêng bạn, bằng một nửa cái bóng của 300 nm. Trước hết hãy đoán tầng dừng dời xuống bao nhiêu kilômét.

*Điều mà bài này không cho thấy.* Bảng là trung bình của nhiều ngày ở các vĩ độ trung bình. Ozone thì đã được đo, còn ánh sáng thì không: bạn tính nó bằng định luật. Ánh sáng mà không khí và bụi hắt sang bên bị bỏ qua.
:::
