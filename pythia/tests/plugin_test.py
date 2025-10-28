from pythia.plugin import (
    PluginHook,
    register_plugin_function,
    load_plugins,
    run_plugin_functions,
)


def test_register_with_invalid_hook():
    plugins = {}
    plugins1 = register_plugin_function("false_hook", "not a function", "", plugins)
    assert plugins1 == {}


def test_register_with_invalid_fun():
    plugins = {}
    plugins1 = register_plugin_function(
        PluginHook.pre_analytics, "not a function", "", plugins
    )
    assert plugins1 == {}


def test_register_with_invalid_config():
    plugins = {}
    plugins1 = register_plugin_function(
        PluginHook.post_analytics, sample_function, "", plugins
    )
    assert plugins1 == {}


def test_register_twice():
    plugins = {}
    plugins1 = {}
    plugins2 = {}
    plugins1 = register_plugin_function(
        PluginHook.pre_analytics, sample_function, {}, plugins
    )
    plugins2 = register_plugin_function(
        PluginHook.pre_analytics, sample_function, {"a": 1}, plugins1
    )
    assert plugins1 == {
        PluginHook.pre_analytics: [{"fun": sample_function, "config": {}}]
    }
    assert plugins1 == plugins2


def test_register_properly():
    plugins = {}
    plugins1 = {}
    plugins1 = register_plugin_function(
        PluginHook.post_build_context, sample_function, {}, plugins
    )
    assert plugins1 == {
        PluginHook.post_build_context: [{"fun": sample_function, "config": {}}]
    }


def sample_function(config, context):
    return context


def test_load_plugin():
    import pythia.plugins.test_plugin

    config = {"plugins": [{"plugin": "test_plugin", "params": {}}]}
    plugins = {}
    plugins1 = {}
    plugins1 = load_plugins(config, plugins)
    assert PluginHook.post_config in plugins1
    assert len(plugins1[PluginHook.post_config]) == 1
    assert (
        plugins1[PluginHook.post_config][0]["fun"]
        == pythia.plugins.test_plugin.sample_function
    )
    assert plugins1[PluginHook.post_config][0]["config"] == {
        "plugin": "test_plugin",
        "params": {},
    }


def test_plugin_manual_execution():
    config = {"plugins": [{"plugin": "test_plugin", "params": {}}]}
    plugins = {}
    plugins1 = {}
    plugins1 = load_plugins(config, plugins)

    plugin = plugins1[PluginHook.post_config][0]
    result = plugin["fun"](config=plugin["config"])
    assert result["retval"] == 1


def test_plugin_auto_execution():
    config = {"plugins": [{"plugin": "test_plugin", "params": {}}]}
    plugins = {}
    plugins1 = {}
    plugins1 = load_plugins(config, plugins)
    context = {"context_value": 7}
    context1 = run_plugin_functions(
        PluginHook.post_build_context, plugins1, context=context.copy()
    ).get("context")
    context2 = run_plugin_functions(PluginHook.post_build_context, plugins1).get(
        "context", None
    )
    assert context1["context_value"] == 8
    assert context["context_value"] == 7
    assert context2["context_value"] == 3


def test_no_plugin_does_not_change_context():
    config = {"plugins": [{"plugin": "test_plugin", "params": {}}]}
    plugins = {}
    plugins1 = load_plugins(config, plugins)
    context = {"hello": "there"}
    context1 = run_plugin_functions(
        PluginHook.post_build_context, plugins, context=context.copy()
    ).get("context")
    assert context == context1
    context2 = run_plugin_functions(
        PluginHook.post_build_context, plugins1, context=context.copy()
    ).get("context")
    assert context1 != context2
    assert context2 == {**context, **{"context_value": 3}}
