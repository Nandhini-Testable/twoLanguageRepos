$ErrorActionPreference = "Stop"
$Root = Resolve-Path (Join-Path $PSScriptRoot "..")
$Out = Join-Path $Root "cmake-out"

cmake -S $Root -B $Out -DCMAKE_BUILD_TYPE=Release
cmake --build $Out --config Release --target cjson multilang_cjson_cpp

$dllNames = @("multilang_cjson_cpp.dll", "libcjson_cjson.dll", "cjson.dll")
$searchRoots = @(
    (Join-Path $Out "lib"),
    (Join-Path $Out "lib/Release"),
    (Join-Path $Out "bin"),
    (Join-Path $Out "bin/Release"),
    (Join-Path $Out "Release"),
    $Out
)
$foundCpp = $false
foreach ($dir in $searchRoots) {
    foreach ($name in @("multilang_cjson_cpp.dll", "libmultilang_cjson_cpp.dll")) {
        $candidate = Join-Path $dir $name
        if (Test-Path $candidate) {
            $foundCpp = $true
            break
        }
    }
    if ($foundCpp) { break }
}
if (-not $foundCpp) {
    throw "multilang_cjson_cpp.dll was not produced. Built targets: cjson, multilang_cjson_cpp under $Out"
}

Write-Host "Built libcjson and libmultilang_cjson_cpp under $Out"