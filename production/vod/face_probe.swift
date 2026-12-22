// 사진에서 인물 마스크와 얼굴 랜드마크를 뽑습니다(macOS Vision, 로컬 실행).
import Foundation
import Vision
import CoreImage
import AppKit

let args = CommandLine.arguments
let src = URL(fileURLWithPath: args[1]), outDir = URL(fileURLWithPath: args[2])
let image = NSImage(contentsOf: src)!
let cg = image.cgImage(forProposedRect: nil, context: nil, hints: nil)!
let W = CGFloat(cg.width), H = CGFloat(cg.height)
let handler = VNImageRequestHandler(cgImage: cg, options: [:])
let seg = VNGeneratePersonSegmentationRequest()
seg.qualityLevel = .accurate
seg.outputPixelFormat = kCVPixelFormatType_OneComponent8
let face = VNDetectFaceLandmarksRequest()
try handler.perform([seg, face])

let mask = CIImage(cvPixelBuffer: seg.results!.first!.pixelBuffer)
let scaled = mask.transformed(by: CGAffineTransform(scaleX: W / mask.extent.width, y: H / mask.extent.height))
let ctx = CIContext()
let rep = NSBitmapImageRep(cgImage: ctx.createCGImage(scaled, from: CGRect(x: 0, y: 0, width: W, height: H))!)
try rep.representation(using: .png, properties: [:])!.write(to: outDir.appendingPathComponent("mask.png"))

var out: [String: Any] = ["width": W, "height": H]
if let f = face.results?.first, let lm = f.landmarks {
    let b = f.boundingBox
    func pts(_ r: VNFaceLandmarkRegion2D?) -> [[CGFloat]] {
        (r?.normalizedPoints ?? []).map { p in
            [(b.origin.x + p.x * b.width) * W, (1 - (b.origin.y + p.y * b.height)) * H]
        }
    }
    out["box"] = [b.origin.x * W, (1 - b.origin.y - b.height) * H, b.width * W, b.height * H]
    out["outerLips"] = pts(lm.outerLips); out["innerLips"] = pts(lm.innerLips)
    out["faceContour"] = pts(lm.faceContour); out["leftEye"] = pts(lm.leftEye); out["rightEye"] = pts(lm.rightEye)
    out["nose"] = pts(lm.nose)
}
try JSONSerialization.data(withJSONObject: out, options: [.prettyPrinted])
    .write(to: outDir.appendingPathComponent("landmarks.json"))
print("ok")
