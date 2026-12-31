"""Check TOML syntax and optionally verify the generated Benchmark results."""

import argparse
from pathlib import Path
import sys
import tomllib

if __package__:
    from . import benchmark_results, logo_resources
    from .build import lab_names, load_sources, validate_definition
else:
    import benchmark_results
    import logo_resources
    from build import lab_names, load_sources, validate_definition

ROOT = Path(__file__).resolve().parent.parent
DATA_DIRS = ("models", "benchmarks", "archive/benchmarks", "i18n", benchmark_results.DIRECTORY)


def main(root: Path = ROOT, *, check_results=False, check_logo_render=False) -> int:
    files = sorted(
        path
        for directory in DATA_DIRS
        for path in (root / directory).rglob("*.toml")
        if path.is_file()
    )
    for spec in (logo_resources.LOGO_SPEC, "config/benchmark-selection.toml"):
        if (root / spec).exists():
            files.append(root / spec)
    if not files:
        print(f"未找到 TOML 文件（{', '.join(DATA_DIRS)}）。", file=sys.stderr)
        return 1

    failed = 0
    for path in files:
        try:
            with path.open("rb") as source:
                data = tomllib.load(source)
            if path.is_relative_to(root / "archive/benchmarks"):
                validate_definition(data)
        except (ValueError, UnicodeDecodeError, OSError) as error:
            failed += 1
            print(f"{path.relative_to(root)}: {error}", file=sys.stderr)

    print(f"检查 {len(files)} 个 TOML 文件：成功 {len(files) - failed}，失败 {failed}。")
    if failed:
        return 1
    labs = {path.parent.name for path in (root / "models").glob("*/*.toml")}
    if labs or (root / "config/labs.toml").exists():
        try:
            lab_names(root, labs)
        except (OSError, ValueError) as error:
            print(f"LAB 校验失败：{error}", file=sys.stderr)
            return 1
        print(f"LAB 显示名称校验通过：{len(labs)} 个研发机构。")
    if (root / logo_resources.LOGO_SPEC).exists() or (root / "logos").exists():
        try:
            models, _, _ = load_sources(root)
            logo_resources.load(root, models)
        except (OSError, ValueError, TypeError) as error:
            print(f"Logo 校验失败：{error}", file=sys.stderr)
            return 1
        print("Logo 校验通过。")
        if check_logo_render:
            try:
                if __package__:
                    from .normalize_logos import Renderer, selected_files, bounds
                else:
                    from normalize_logos import Renderer, selected_files, bounds
                renderer = Renderer()
                paths = selected_files(root, [])
                for path in paths:
                    try:
                        bounds(renderer.render(path.read_bytes().decode("utf-8"), size=512))
                    except (ValueError, OSError) as error:
                        raise ValueError(f"{path.relative_to(root)}: {error}") from error
                print(f"SVG 渲染校验通过：{len(paths)} 个非空透明画布。")
            except (ImportError, RuntimeError, ValueError, OSError) as error:
                print(f"SVG 渲染校验失败：{error}", file=sys.stderr)
                return 1
    if check_results:
        try:
            models, definitions, _ = load_sources(root)
            results, _ = benchmark_results.collect_results(models, definitions)
            expected = benchmark_results.toml_documents(results)
            actual = benchmark_results.existing_toml(root / benchmark_results.DIRECTORY)
        except (OSError, ValueError, TypeError) as error:
            print(f"Benchmark 成绩校验失败：{error}", file=sys.stderr)
            return 1
        differing = sorted(path for path in expected.keys() | actual.keys()
                           if expected.get(path) != actual.get(path))
        if differing:
            print("汇总结果与源数据不一致，请运行 python3 scripts/build.py。", file=sys.stderr)
            for path in differing:
                print(f"{benchmark_results.DIRECTORY}/{path.as_posix()}", file=sys.stderr)
            return 1
        print(f"Benchmark 汇总校验通过：{len(expected)} 个 TOML 文件与源数据一致。")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-results", action="store_true", help="verify benchmark-results/ against source data")
    parser.add_argument("--check-logo-render", action="store_true", help="render all SVG logos and reject fully transparent images (requires librsvg/cairo and Pillow)")
    args = parser.parse_args()
    sys.exit(main(check_results=args.check_results, check_logo_render=args.check_logo_render))
