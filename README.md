# openworld-lab

Kiểm toán exact-Fraction abstract arXiv:2612.45474 — *Towards Open-World
Video World Models* (Amol Harsh, Jean Lahoud, Rao Muhammad Anwer, Hisham
Cholakkal, Vineeth N Balasubramanian, Salman Khan, Fahad Shahbaz Khan,
nộp 28/12/2026). Chỉ đọc abstract chính thức trên arXiv, không tái lập
thí nghiệm gốc.

Năm model video world model open-weight quay camera 360° quanh vật thể từ
một ảnh + caption, vật quen (lấy từ dữ liệu huấn luyện của mọi model)
ghép cặp vật lạ (ảnh đầu vào được kiểm chứng xa dữ liệu huấn luyện điều
khiển camera). Hai metric: RVF (so với ảnh ground-truth) và EVF (so với
kỳ vọng định trước, không cần ground-truth). Nền được giữ ở 90% view đã
tới được, vật thể chỉ 38%. Vật quen hơn vật lạ 13,9 điểm RVF / 16,8 điểm
EVF. Guidance 3D không huấn luyện (tổng hợp view chưa thấy, nâng thành
asset 3D, dùng điều kiện hóa model) trên hơn 100 ca lỗi bị gắn cờ: RVF
26,3 → 59,2, EVF 29,9 → 76,4, khoảng quen–lạ hẹp còn 4,8 / 2,6 điểm.
Abstract không nêu điểm tuyệt đối quen/lạ của benchmark chính, mẫu số
view đã tới hay tỉ lệ tới được, phân rã từng model, số ca lỗi chính xác,
khoảng tin cậy, hay chi phí tính của guidance.

## Phát hiện

- **Bất đối xứng nền/vật rõ hơn ở phía lỗi**: tỉ lệ giữ được chênh
  45/19 ≈ 2,37 lần, nhưng tỉ lệ mất chênh 31/5 = 6,2 lần (62% vs 10%).
  Từ hai biên phân phối suy được: cả nền lẫn vật cùng giữ chỉ nằm trong
  [28%; 38%] view đã tới, và **ít nhất 52% view giữ nền nhưng mất vật**
  — cảnh trông đúng trong khi chủ thể đã biến mất/biến dạng.
- **"View đã tới được" là điều kiện hóa trên thành công**: tỉ lệ tới
  được view đích không nêu, nên 38% là cận trên của tỉ lệ giữ vật không
  điều kiện; đồ chơi tỉ lệ tới 1/2 → giữ vật thật 19%, 1/4 → 9,5%.
- **Guidance đo trên ca lỗi bị gắn cờ, không phải mọi view**: +32,9 điểm
  RVF (tương đối 329/263 ≈ +125,1%, cắt lỗi 329/737 ≈ 44,6%) và +46,5
  điểm EVF (+155,5%, cắt lỗi 465/701 ≈ 66,3%) là gain trên tập con thất
  bại nhất. Nếu ca gắn cờ chiếm f tổng số view và guidance không đổi
  phần còn lại, gain toàn cục tối đa f × 32,9 điểm RVF (f = 1/10 →
  +3,29 điểm). Abstract không nêu f, cũng không nêu guidance có làm
  xấu view vốn tốt hay không.
- **Khoảng quen–lạ hẹp không đều**: RVF đóng 91/139 ≈ 65,5% khoảng
  (còn dư 34,5%), EVF đóng 71/84 ≈ 84,5% (còn dư 15,5%) — guidance
  sửa tính nhất quán kỳ vọng tốt hơn độ trung thực ground-truth, và
  lỗi dư RVF sau guidance vẫn 40,8 điểm so với EVF 23,6 điểm.
- **Khoảng điểm không có điểm tuyệt đối**: 13,9 điểm RVF có thể là
  30 → 43,9 (hơn tương đối 46,3%) hoặc 70 → 83,9 (19,9%); abstract
  không cho biết benchmark chính nằm ở vùng điểm nào, nên độ lớn thực
  của "familiarity gap" chưa quy được.
- **Mẫu số mờ**: "hơn 100 ca" trên 5 model là >20 ca/model nếu chia đều
  (phân chia không nêu); 90%/38% in số nguyên (38% thật trong
  [37,5; 38,5)) cạnh các điểm một thập phân. "Training-free" không
  đồng nghĩa miễn phí tính toán: tổng hợp view + dựng asset 3D cho từng
  vật, chi phí không nêu.

## Chạy

```bash
python3 -m unittest -v   # 11 test, thư viện chuẩn thuần
python3 benchmark.py     # in các bảng kiểm toán
```

## English summary

Exact-Fraction audit of the arXiv:2612.45474 abstract (open-world video
world models, 5 open-weight models, 360° orbit): background preserved in
90% of reached views vs object 38% (failure-rate ratio 6.2x; at least
52% of reached views keep the background but lose the object);
familiarity gap 13.9 RVF / 16.8 EVF points with no absolute scores;
training-free 3D guidance gains (+32.9 RVF / +46.5 EVF points, gap
closed 65.5% / 84.5%) measured only on >100 flagged failure cases, so
the overall gain is bounded by the unstated failure share. Stdlib-only
Python, 11 tests.
