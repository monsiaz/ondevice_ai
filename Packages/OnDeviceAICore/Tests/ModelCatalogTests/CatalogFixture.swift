import Foundation
import ModelCatalog

/// Builds catalog JSON one field at a time, so each test states only the field it is about.
struct CatalogFixture {
    var models = [ModelFixture().json]
    var chips =
        [
            #"{"name": "A18", "speed": {"millisecondsPerGigabyte": 20, "interceptMilliseconds": 1, "basis": "extrapolated", "smallestWeightBytes": 300000000, "largestWeightBytes": 3000000000}}"#,
        ]
    var devices = [DeviceFixture().json]
    var day = "2026-12-11"

    var data: Data {
        Data("""
        {"benchmark": {"day": "\(day)", "machine": "MacBook Pro", "chip": "Apple M5 Max", "runtime": "mlx-swift-lm"},
         "chips": [\(chips.joined(separator: ","))],
         "devices": [\(devices.joined(separator: ","))],
         "models": [\(models.joined(separator: ","))],
         "speedSources": [{"name": "edge-llm-bench", "url": "https://github.com/john-rocky/edge-llm-bench"}]}
        """.utf8)
    }

    var failure: CatalogDecodingFailure? {
        do {
            _ = try decodeCatalog(data)
            return nil
        } catch {
            return error
        }
    }
}

struct ModelFixture {
    var id = "mlx-community/Qwen3-4B-4bit"
    var downloadBytes: Int64 = 2_277_297_903
    var languageWeightBytes: Int64 = 2_262_920_192
    var minimumMemoryBytes: Int64 = 4_831_838_208
    var contextTokens = 40960
    var licenseURL = "https://www.apache.org/licenses/LICENSE-2.0"
    var strengths = #"["general", "reasoning"]"#
    var qualityPassed = 27
    var qualityTotal = 30
    var tokensPerSecond = 108.6
    var publishedSpeeds = "[]"

    var json: String {
        """
        {"id": "\(id)", "name": "Qwen3 4B", "publisher": "Alibaba", "family": "Qwen", "parameterCount": "4B",
         "quantization": "4-bit", "downloadBytes": \(downloadBytes),
         "languageWeightBytes": \(languageWeightBytes), "minimumMemoryBytes": \(minimumMemoryBytes),
         "contextTokens": \(contextTokens),
         "license": {"name": "Apache 2.0", "url": "\(licenseURL)", "terms": "permissive"},
         "languages": ["en", "fr"], "strengths": \(strengths), "summaryKey": "catalog.qwen3_4b.summary",
         "benchmark": {"qualityPassed": \(qualityPassed), "qualityTotal": \(qualityTotal),
                       "tokensPerSecond": \(tokensPerSecond), "peakMemoryBytes": 2900000000},
         "publishedSpeeds": \(publishedSpeeds)}
        """
    }
}

struct DeviceFixture {
    var name = "iPhone 16"
    var chip = "A18"
    var memoryGB = 8
    var identifiers = #"["iPhone17,3"]"#

    var json: String {
        """
        {"name": "\(name)", "kind": "iphone", "year": 2024, "chip": "\(chip)", "memoryGB": \(memoryGB),
         "appleIntelligence": true, "identifiers": \(identifiers)}
        """
    }
}
